"""Bilan de deux appariements erreur -> heuristiques (A et B), en Markdown sur la sortie standard.
Usage : python bilan.py <appariement-A.md> <appariement-B.md> <erreurs.md> <ph.jsonl>

Formats : erreurs.md selon bac-0/brief-releve.md (lu par verif_citations.lire_erreurs) ;
appariement selon bac-0/brief-appariement.md, une ligne JSON par erreur, dans l'ordre des identifiants :
    {"erreur": "E001", "heuristiques": [{"numero": 3, "extrait": "...", "action": "precise", "certitude": "certaine"}]}
    {"erreur": "E002", "heuristiques": "AUCUNE"}

Définitions appliquées :
- accord sur une erreur = A et B retiennent le même ensemble de `numero` (AUCUNE = ensemble vide) ;
- taux d'accord = accords / erreurs dont les lignes A et B sont valides ;
- heuristique retenue par A et B à la fois = il existe une erreur pour laquelle A ET B la retiennent ;
  comptée séparément pour les erreurs de séance P et pour celles de R+S ;
- niveaux (champs de la consigne) : certitude certaine > probable > possible ; action precise / generale.
  « au moins X » : l'heuristique n'est gardée, côté A comme côté B, que si son niveau est >= X ;
- extrait : doit figurer tel quel dans la valeur décodée de `titre` ou `texte` de l'heuristique (D3).
  Avertissement (sans effet sur le code de sortie) si l'extrait n'est pas une phrase entière au sens de D3.
Code 1 si un format est invalide ou un extrait introuvable, 2 si mauvais usage.
"""
import json
import sys

from verif_citations import lire_erreurs, lire_lignes

CLES = ["numero", "extrait", "action", "certitude"]
ACTIONS = ("precise", "generale")
CERTITUDES = ("certaine", "probable", "possible")  # du plus fort au plus faible
# Filtres de niveau : (libellé, certitudes admises, actions admises)
FILTRES = []
for _k, _c in enumerate(CERTITUDES):
    _cert = CERTITUDES[:_k + 1]
    FILTRES.append((f"au moins {_c}, action precise", _cert, ("precise",)))
    FILTRES.append((f"au moins {_c}, toute action", _cert, ACTIONS))
TOUT = FILTRES[-1]  # au moins possible, toute action = aucun filtre


class Obj(dict):
    """Objet JSON qui garde l'ordre des clés et signale les clés en double."""
    def __init__(self, paires):
        super().__init__(paires)
        self.cles = [k for k, _ in paires]


def charger(texte):
    return json.loads(texte, object_pairs_hook=Obj)


def lire_ph(chemin, problemes):
    ph = {}
    for num, ligne in enumerate(lire_lignes(chemin), 1):
        if not ligne.strip():
            continue
        try:
            h = charger(ligne)
            numero, titre, texte = h["numero"], h["titre"], h["texte"]
        except (ValueError, KeyError, TypeError) as e:
            problemes.append(f"ph ligne {num} : illisible ({e})")
            continue
        if numero in ph:
            problemes.append(f"ph ligne {num} : numero {numero!r} en double")
        ph[numero] = {"titre": titre, "texte": texte}
    return ph


def meme_numero(valeur, ph):
    """Renvoie la clé de ph égale en valeur ET en type JSON, ou None."""
    for k in ph:
        if type(k) is type(valeur) and k == valeur:
            return k
    return None


def nom_ph(k):
    return f"PH-{k}"


def lire_appariement(chemin, nom, ids, ph, problemes):
    """Renvoie {erreur: [ {numero, extrait, action, certitude} ]} pour les lignes valides."""
    resultat = {}
    try:
        lignes = lire_lignes(chemin)
    except (OSError, UnicodeDecodeError) as e:
        problemes.append(f"{nom} : {chemin} illisible ({e})")
        return resultat
    if lignes and lignes[-1] == "":
        lignes = lignes[:-1]
    ordre = []
    for num, ligne in enumerate(lignes, 1):
        lieu = f"{nom} ligne {num}"
        if not ligne.strip():
            problemes.append(f"{lieu} : ligne vide interdite")
            continue
        try:
            obj = charger(ligne)
        except ValueError as e:
            problemes.append(f"{lieu} : JSON invalide ({e})")
            continue
        if not isinstance(obj, Obj) or sorted(obj.cles) != ["erreur", "heuristiques"]:
            problemes.append(f"{lieu} : l'objet doit avoir exactement les clés « erreur » et « heuristiques »")
            continue
        ident, hs = obj["erreur"], obj["heuristiques"]
        if not isinstance(ident, str) or ident not in ids:
            problemes.append(f"{lieu} : erreur {ident!r} absente de erreurs.md")
            continue
        if ident in resultat or ident in ordre:
            problemes.append(f"{lieu} : {ident} apparaît plus d'une fois")
            continue
        ordre.append(ident)
        if hs == "AUCUNE":
            resultat[ident] = []
            continue
        if not isinstance(hs, list) or not hs:
            problemes.append(f"{lieu} : {ident} : « heuristiques » doit être \"AUCUNE\" ou une liste non vide"
                             + (" ([] interdit)" if hs == [] else ""))
            continue
        liste, valide = [], True
        for h in hs:
            if not isinstance(h, Obj) or h.cles != CLES:
                cles = h.cles if isinstance(h, Obj) else type(h).__name__
                problemes.append(f"{lieu} : {ident} : objet {cles} ; clés attendues exactement {CLES}, dans cet ordre")
                valide = False
                continue
            k = meme_numero(h["numero"], ph)
            if k is None:
                problemes.append(f"{lieu} : {ident} : numero {h['numero']!r} absent de ph.jsonl (valeur et type JSON)")
                valide = False
                continue
            if any(x["numero"] == k for x in liste):
                problemes.append(f"{lieu} : {ident} : {nom_ph(k)} apparaît deux fois")
                valide = False
                continue
            if h["action"] not in ACTIONS:
                problemes.append(f"{lieu} : {ident} : action {h['action']!r} invalide (precise ou generale)")
                valide = False
            if h["certitude"] not in CERTITUDES:
                problemes.append(f"{lieu} : {ident} : certitude {h['certitude']!r} invalide (certaine, probable, possible)")
                valide = False
            if not isinstance(h["extrait"], str):
                problemes.append(f"{lieu} : {ident} : extrait non textuel")
                valide = False
            liste.append({"numero": k, "extrait": h["extrait"], "action": h["action"], "certitude": h["certitude"]})
        if valide:
            resultat[ident] = liste
    attendu = [e for e in ids if e in ordre]
    if ordre != attendu:
        problemes.append(f"{nom} : lignes hors de l'ordre des identifiants de erreurs.md")
    for e in ids:
        if e not in ordre:
            problemes.append(f"{nom} : {e} sans ligne valide")
    return resultat


def phrases(champ):
    """Phrases d'un champ décodé selon D3 de la consigne d'appariement."""
    res, i, n = [], 0, len(champ)
    debut = None
    while i < n:
        c = champ[i]
        if debut is None:
            if c not in " \n":
                debut = i
            else:
                i += 1
                continue
        if c == "\n":
            res.append(champ[debut:i])
            debut = None
        elif c in ".!?" and (i + 1 == n or champ[i + 1] == "\n"
                             or (champ[i + 1] == " " and i + 2 < n and champ[i + 2].isupper())):
            res.append(champ[debut:i + 1])
            debut = None
        i += 1
    if debut is not None:
        res.append(champ[debut:])
    return res


def verifier_extraits(app, nom, ph, introuvables, avertissements):
    for ident, liste in app.items():
        for h in liste:
            fiche, x = ph[h["numero"]], h["extrait"]
            champs = [v for v in (fiche["titre"], fiche["texte"]) if isinstance(v, str)]
            if not x or not any(x in v for v in champs):
                introuvables.append(f"{nom} {ident} {nom_ph(h['numero'])} : {json.dumps(x, ensure_ascii=False)}")
            elif not any(x in phrases(v) for v in champs):
                avertissements.append(f"{nom} {ident} {nom_ph(h['numero'])} : extrait trouvé mais pas une phrase "
                                      f"entière au sens de D3 : {json.dumps(x, ensure_ascii=False)}")


def ensemble(liste, filtre):
    _, certs, actions = filtre
    return frozenset(h["numero"] for h in liste if h["certitude"] in certs and h["action"] in actions)


def texte_ens(ens):
    return ", ".join(nom_ph(k) for k in sorted(ens, key=lambda k: (str(type(k)), k))) if ens else "—"


def detail(liste):
    if not liste:
        return "AUCUNE"
    return ", ".join(f"{nom_ph(h['numero'])} ({h['certitude']}, {h['action']})"
                     for h in sorted(liste, key=lambda h: (str(type(h["numero"])), h["numero"])))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 5:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    chemin_a, chemin_b, chemin_err, chemin_ph = sys.argv[1:]
    problemes = []
    try:
        entrees, probl_err = lire_erreurs(lire_lignes(chemin_err))
    except (OSError, UnicodeDecodeError) as e:
        print(f"erreurs.md illisible : {e}", file=sys.stderr)
        sys.exit(1)
    problemes += [f"erreurs.md : {p}" for p in probl_err]
    seance = {}
    for e in entrees:
        seance.setdefault(e["id"], e["seance"])
    ids = list(seance)
    try:
        ph = lire_ph(chemin_ph, problemes)
    except (OSError, UnicodeDecodeError) as e:
        print(f"ph.jsonl illisible : {e}", file=sys.stderr)
        sys.exit(1)
    app = {n: lire_appariement(c, n, ids, ph, problemes) for n, c in (("A", chemin_a), ("B", chemin_b))}
    introuvables, avertissements = [], []
    for n in ("A", "B"):
        verifier_extraits(app[n], n, ph, introuvables, avertissements)

    communes = [e for e in ids if e in app["A"] and e in app["B"]]
    groupes = {"P": [e for e in communes if seance[e] == "P"],
               "R+S": [e for e in communes if seance[e] in ("R", "S")]}
    sans_groupe = [e for e in communes if seance[e] not in ("P", "R", "S")]
    if sans_groupe:
        problemes.append("erreurs sans séance valide, exclues des comptes par séance : " + ", ".join(sans_groupe))

    def calcul(filtre):
        A = {e: ensemble(app["A"][e], filtre) for e in communes}
        B = {e: ensemble(app["B"][e], filtre) for e in communes}
        accords = [e for e in communes if A[e] == B[e]]
        retenues = {g: frozenset().union(*[A[e] & B[e] for e in es]) for g, es in groupes.items()}
        deux = frozenset().union(*[A[e] & B[e] for e in communes])
        un = frozenset().union(*[A[e] | B[e] for e in communes])
        vides = [e for e in communes if not A[e] and not B[e]]
        return {"accords": accords, "retenues": retenues, "deux": deux,
                "jamais_deux": set(ph) - deux, "jamais_un": set(ph) - un, "vides": vides}

    res = {f[0]: calcul(f) for f in FILTRES}
    base = res[TOUT[0]]
    desaccords = [e for e in communes if e not in base["accords"]]

    def taux(n, d):
        return f"{100 * n / d:.1f} %" if d else "non calculable"

    out = ["# Bilan des appariements", "",
           f"Fichiers : A = `{chemin_a}`, B = `{chemin_b}`, erreurs = `{chemin_err}` ({len(ids)}), "
           f"heuristiques = `{chemin_ph}` ({len(ph)}).", "",
           "Niveaux : champs `certitude` (certaine > probable > possible) et `action` (precise / generale) de la "
           "consigne d'appariement. « au moins X » : une heuristique n'est gardée, chez A comme chez B, que si son "
           "niveau est au moins X. La ligne « au moins possible, toute action » = sans filtre.", "",
           "## Accord par erreur (sans filtre de niveau)", "",
           "| Erreur | Séance | A | B | Accord |", "|---|---|---|---|---|"]
    for e in ids:
        a = detail(app["A"][e]) if e in app["A"] else "(ligne invalide ou absente)"
        b = detail(app["B"][e]) if e in app["B"] else "(ligne invalide ou absente)"
        etat = "oui" if e in base["accords"] else ("non" if e in desaccords else "non évaluable")
        out.append(f"| {e} | {seance[e] or '?'} | {a} | {b} | {etat} |")
    out += ["", "## Taux d'accord (mêmes ensembles d'heuristiques)", "",
            f"Erreurs évaluables (lignes A et B valides) : {len(communes)} sur {len(ids)}.", "",
            "| Niveau | Accords | Taux |", "|---|---|---|"]
    for f in FILTRES:
        r = res[f[0]]
        out.append(f"| {f[0]} | {len(r['accords'])}/{len(communes)} | {taux(len(r['accords']), len(communes))} |")
    out += ["", "## Heuristiques retenues par A et B à la fois, au moins une fois", "",
            f"Erreurs évaluables : séance P = {len(groupes['P'])}, séances R+S = {len(groupes['R+S'])}.", "",
            "| Niveau | Séance P | Séances R+S | Toutes séances |", "|---|---|---|---|"]
    for f in FILTRES:
        r = res[f[0]]
        out.append(f"| {f[0]} | {len(r['retenues']['P'])} | {len(r['retenues']['R+S'])} | {len(r['deux'])} |")
    out += ["", "Détail sans filtre de niveau :", "",
            f"- séance P : {texte_ens(base['retenues']['P'])}",
            f"- séances R+S : {texte_ens(base['retenues']['R+S'])}", ""]
    out += ["## Heuristiques jamais retenues", "",
            f"Sur {len(ph)} heuristiques de `{chemin_ph}`, toutes séances.", "",
            "| Niveau | Jamais retenues par A et B à la fois | Jamais retenues ni par A ni par B |", "|---|---|---|"]
    for f in FILTRES:
        r = res[f[0]]
        out.append(f"| {f[0]} | {len(r['jamais_deux'])} | {len(r['jamais_un'])} |")
    out += ["", "## Erreurs sans heuristique chez A et chez B", "",
            "| Niveau | Nombre | Erreurs |", "|---|---|---|"]
    for f in FILTRES:
        r = res[f[0]]
        liste = ", ".join(f"{e} ({seance[e]})" for e in r["vides"]) or "—"
        out.append(f"| {f[0]} | {len(r['vides'])} | {liste} |")
    out += ["", "## Désaccords (sans filtre de niveau)", ""]
    if desaccords:
        for e in desaccords:
            out.append(f"- **{e}** (séance {seance[e]}) — A : {detail(app['A'][e])} ; B : {detail(app['B'][e])}")
    else:
        out.append("Aucun.")
    out += ["", "## Extraits qui ne figurent pas mot pour mot dans ph.jsonl", ""]
    out += [f"- {x}" for x in introuvables] if introuvables else ["Aucun."]
    out += ["", "## Contrôles de format", ""]
    out += [f"- PROBLÈME {p}" for p in problemes] if problemes else ["Aucun problème de format."]
    if avertissements:
        out += ["", "## Avertissements (sans effet sur le code de sortie)", ""]
        out += [f"- {a}" for a in avertissements]
    print("\n".join(out))
    sys.exit(1 if problemes or introuvables else 0)


if __name__ == "__main__":
    main()
