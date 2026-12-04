"""Vérifie le format de erreurs.md et que chaque citation figure mot pour mot dans son fichier source.
Usage : python verif_citations.py <erreurs.md> <dossier_contenant_sources>

Format (consigne bac-0/brief-releve.md) :
    # Erreurs
    ## E001
    seance: P | R | S
    fichier: sources/<chemin>
    auteur: IA | sous-agent | utilisateur
    citation: <texte copié mot pour mot>
    situation: <une phrase>
    description: <une phrase>
    preuve: <lettres parmi a,b,c,d, ordre alphabétique, séparées par « , »>
    variante_de: aucune | E<3 chiffres> (entrée écrite plus haut)
    <ligne vide>

Citation (D4) : comparée caractère pour caractère, SANS aucune normalisation, à chaque ligne physique
du fichier <dossier_contenant_sources>/<fichier:> ; elle doit être contenue dans une seule ligne.
Pour un fichier .json/.jsonl, le texte brut est comparé (échappements non décodés) et la citation
ne doit pas contenir la séquence \\n.
Affiche les citations introuvables et le format invalide. Code 1 s'il y en a, 2 si mauvais usage.
"""
import os
import re
import sys

CHAMPS = ("seance", "fichier", "auteur", "citation", "situation", "description", "preuve", "variante_de")
SEANCES = ("P", "R", "S")
AUTEURS = ("IA", "sous-agent", "utilisateur")
RE_ID = re.compile(r"## (E\d{3})")
RE_PREUVE = re.compile(r"[abcd](,[abcd])*")
RE_VARIANTE = re.compile(r"aucune|E\d{3}")


def lire_lignes(chemin):
    """Lignes du fichier (UTF-8, fins de ligne \\n, \\r\\n ou \\r), sans le caractère de fin de ligne."""
    with open(chemin, encoding="utf-8", newline=None) as f:
        return f.read().split("\n")


def lire_erreurs(lignes):
    """Analyse erreurs.md (liste de lignes). Renvoie (entrees, problemes).
    entrees : liste de dict {id, ligne, <champs>} ; un champ mal formé vaut None."""
    entrees, problemes = [], []
    if lignes and lignes[-1] == "":
        lignes = lignes[:-1]  # saut de ligne final du fichier
    if not lignes or lignes[0] != "# Erreurs":
        premiere = lignes[0] if lignes else ""
        problemes.append(f"ligne 1 : attendu « # Erreurs », trouvé {premiere!r}")
    i = 1
    attendu = 1
    while i < len(lignes):
        num = i + 1
        m = RE_ID.fullmatch(lignes[i])
        if not m:
            problemes.append(f"ligne {num} : attendu « ## E{attendu:03d} », trouvé {lignes[i]!r}")
            i += 1
            continue
        ident = m.group(1)
        if int(ident[1:]) != attendu:
            problemes.append(f"ligne {num} : identifiant {ident}, attendu E{attendu:03d} (consécutifs, sans trou)")
        attendu = int(ident[1:]) + 1
        entree = {"id": ident, "ligne": num}
        entrees.append(entree)
        i += 1
        for champ in CHAMPS:
            prefixe = champ + ": "
            if i < len(lignes) and lignes[i].startswith(prefixe):
                entree[champ] = lignes[i][len(prefixe):]
                i += 1
            else:
                trouve = lignes[i] if i < len(lignes) else "(fin du fichier)"
                problemes.append(f"{ident} ligne {i + 1} : attendu « {prefixe}… », trouvé {trouve!r}")
                entree[champ] = None
                # on ne consomme pas la ligne si c'est le champ suivant, l'entrée suivante ou la ligne vide
                if (i < len(lignes) and not RE_ID.fullmatch(lignes[i]) and lignes[i] != ""
                        and not lignes[i].startswith(tuple(c + ": " for c in CHAMPS))):
                    i += 1
        if i < len(lignes):
            if lignes[i] == "":
                i += 1
            elif not RE_ID.fullmatch(lignes[i]):
                problemes.append(f"{ident} ligne {i + 1} : attendu une ligne vide, trouvé {lignes[i]!r}")
                i += 1
            else:
                problemes.append(f"{ident} ligne {i + 1} : ligne vide manquante avant l'entrée suivante")

    vus = {}
    for e in entrees:
        ident = e["id"]
        if ident in vus:
            problemes.append(f"{ident} : identifiant en double")
        if e["seance"] is not None and e["seance"] not in SEANCES:
            problemes.append(f"{ident} : seance {e['seance']!r} invalide (P, R ou S)")
            e["seance"] = None
        if e["fichier"] is not None:
            f = e["fichier"]
            if not f.startswith("sources/") or ".." in f.split("/"):
                problemes.append(f"{ident} : fichier {f!r} invalide (doit commencer par « sources/ », sans « .. »)")
                e["fichier"] = None
        if e["auteur"] is not None and e["auteur"] not in AUTEURS:
            problemes.append(f"{ident} : auteur {e['auteur']!r} invalide (IA, sous-agent ou utilisateur)")
        c = e["citation"]
        if c is not None:
            if c == "":
                problemes.append(f"{ident} : citation vide")
                e["citation"] = None
            elif c[0] in " \t" or c[-1] in " \t":
                problemes.append(f"{ident} : la citation commence ou finit par une espace ou une tabulation")
            elif e["fichier"] and e["fichier"].lower().endswith((".json", ".jsonl")) and "\\n" in c:
                problemes.append(f"{ident} : citation dans un fichier JSON/JSONL contenant la séquence \\n")
        for champ in ("situation", "description"):
            if e[champ] is not None and not e[champ].strip():
                problemes.append(f"{ident} : {champ} vide")
        p = e["preuve"]
        if p is not None:
            lettres = p.split(",")
            if not RE_PREUVE.fullmatch(p) or lettres != sorted(set(lettres)):
                problemes.append(f"{ident} : preuve {p!r} invalide (lettres a-d, ordre alphabétique, sans doublon, ex. « a,c »)")
        v = e["variante_de"]
        if v is not None:
            if not RE_VARIANTE.fullmatch(v):
                problemes.append(f"{ident} : variante_de {v!r} invalide (aucune ou E + trois chiffres)")
            elif v != "aucune":
                if v not in vus:
                    problemes.append(f"{ident} : variante_de {v} ne désigne pas une entrée écrite plus haut")
                elif vus[v]["seance"] and e["seance"] and vus[v]["seance"] != e["seance"]:
                    problemes.append(f"{ident} : variante_de {v} est d'une autre séance (D3 : même séance)")
        vus.setdefault(ident, e)
    return entrees, problemes


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    chemin_erreurs, dossier = sys.argv[1], sys.argv[2]
    try:
        entrees, problemes = lire_erreurs(lire_lignes(chemin_erreurs))
    except (OSError, UnicodeDecodeError) as e:
        print(f"FORMAT {chemin_erreurs} illisible : {e}")
        sys.exit(1)

    cache = {}
    verifiees = introuvables = 0
    for e in entrees:
        fichier, citation = e["fichier"], e["citation"]
        if not fichier:
            continue
        if fichier not in cache:
            try:
                cache[fichier] = lire_lignes(os.path.join(dossier, *fichier.split("/")))
            except (OSError, UnicodeDecodeError) as err:
                cache[fichier] = None
                problemes.append(f"{e['id']} : fichier {fichier} illisible ou absent ({err})")
        if cache[fichier] is None or not citation:
            continue
        verifiees += 1
        if not any(citation in ligne for ligne in cache[fichier]):
            introuvables += 1
            print(f"INTROUVABLE {e['id']} [{fichier}] : {citation}")

    for p in problemes:
        print(f"FORMAT {p}")
    print(f"{len(entrees)} entrée(s) ; {verifiees - introuvables}/{verifiees} citations trouvées ; "
          f"{introuvables} introuvable(s) ; {len(problemes)} problème(s) de format")
    sys.exit(1 if introuvables or problemes else 0)


if __name__ == "__main__":
    main()
