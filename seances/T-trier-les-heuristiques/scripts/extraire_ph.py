"""Extrait les heuristiques PH-1 à PH-55 d'un rapport de revue.
Usage : python extraire_ph.py <revue-O.md> <ph.jsonl>

Une heuristique = un titre « ### PH-<k>. <titre> » suivi de tout son texte,
jusqu'au titre suivant (ou la fin du fichier).
Sortie : une ligne JSON par heuristique :
  {"numero": k, "titre": ..., "texte": ..., "etape": ...}
- texte : les lignes sous le titre, copiées telles quelles (lignes vides de fin retirées) ;
- etape : la valeur de « À insérer dans : ... » si elle nomme une étape du protocole
  (contient « étape »), sinon null.
Code 1 si on ne trouve pas exactement 55 heuristiques numérotées 1 à 55 sans trou ni doublon,
ou si un titre « ### PH-... » est mal formé.
"""
import json
import re
import sys

ATTENDU = 55
TITRE = re.compile(r"^### PH-(\d+)\. (.+?)\s*$")
INSERER = re.compile(r"À insérer dans : (.+?)\.?\s*$", re.MULTILINE)


def extraire(lignes):
    """Renvoie (heuristiques, erreurs)."""
    heuristiques, erreurs = [], []
    courante = None
    for num_ligne, ligne in enumerate(lignes, 1):
        if ligne.startswith("#"):
            if courante is not None:
                heuristiques.append(courante)
                courante = None
            m = TITRE.match(ligne)
            if m:
                courante = {"numero": int(m.group(1)), "titre": m.group(2), "lignes": []}
            elif ligne.lstrip("#").strip().startswith("PH-"):
                erreurs.append(f"ligne {num_ligne} : titre PH mal formé : {ligne}")
            continue
        if courante is not None:
            courante["lignes"].append(ligne)
    if courante is not None:
        heuristiques.append(courante)

    resultat = []
    for h in heuristiques:
        texte = "\n".join(h["lignes"]).rstrip()
        m = INSERER.search(texte)
        etape = m.group(1) if m and "étape" in m.group(1) else None
        resultat.append({"numero": h["numero"], "titre": h["titre"], "texte": texte, "etape": etape})
    return resultat, erreurs


def controler(heuristiques):
    erreurs = []
    numeros = [h["numero"] for h in heuristiques]
    if len(numeros) != ATTENDU:
        erreurs.append(f"{len(numeros)} heuristiques trouvées, {ATTENDU} attendues")
    doublons = sorted({n for n in numeros if numeros.count(n) > 1})
    if doublons:
        erreurs.append("doublons : " + ", ".join(f"PH-{n}" for n in doublons))
    manquants = sorted(set(range(1, ATTENDU + 1)) - set(numeros))
    if manquants:
        erreurs.append("manquants : " + ", ".join(f"PH-{n}" for n in manquants))
    hors = sorted(n for n in set(numeros) if not 1 <= n <= ATTENDU)
    if hors:
        erreurs.append("hors de 1..55 : " + ", ".join(f"PH-{n}" for n in hors))
    vides = [h["numero"] for h in heuristiques if not h["texte"].strip()]
    if vides:
        erreurs.append("texte vide : " + ", ".join(f"PH-{n}" for n in vides))
    return erreurs


def main():
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        lignes = f.read().splitlines()
    heuristiques, erreurs = extraire(lignes)
    erreurs += controler(heuristiques)
    if erreurs:
        for e in erreurs:
            print("ERREUR", e, file=sys.stderr)
        print("Aucun fichier écrit.", file=sys.stderr)
        sys.exit(1)
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
        for h in heuristiques:
            f.write(json.dumps(h, ensure_ascii=False) + "\n")
    avec_etape = sum(1 for h in heuristiques if h["etape"] is not None)
    print(f"{len(heuristiques)} heuristiques écrites dans {sys.argv[2]} "
          f"({avec_etape} avec étape, {len(heuristiques) - avec_etape} sans)")


if __name__ == "__main__":
    main()
