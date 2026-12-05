"""orchestre.py : séance AA, le protocole IA sur l'horizon du 05/12, sans l'utilisateur.

  python orchestre.py init          crée la source du contrat et la séance d'atelier
  python orchestre.py run 01 02 ... prépare le brief, lance l'étape (modèle imposé), contrôle
  python orchestre.py rendre        écrit horizon-reecrit.md depuis les données

Les contrôles sont des scripts : ils ne jugent pas le sens, ils le comparent (lettres,
citations exactes, couverture). Les agrégats vont dans donnees/.
"""
import csv
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__))
PROJET = os.path.abspath(os.path.join(ICI, "..", ".."))
HORIZON = os.path.join(PROJET, "horizon", "2026-12-05.md")
ATELIER_SRC = os.path.join(PROJET, "outils", "atelier")
RACINE = os.path.expanduser("~/ateliers/AA-horizon").replace(os.sep, "/")
SOURCE = os.path.join(ICI, "atelier-source")
DONNEES = os.path.join(ICI, "donnees")
CLAUDE = shutil.which("claude") or "claude"
PLAFOND = 20.0
SEANCE = "aa"
FIN_ENTETE = "<!-- fin de l'en-tête généré -->"

MODELES = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5",
           "fable": "claude-fable-5-2", "haiku": "claude-haiku-5-5"}

# numero, role, modèle, format de sortie, contenu du nom de fichier
ETAPES = [
    ("01", "eclateur", "opus", "questions", "questions"),
    ("02", "eclateur", "sonnet", "questions", "questions"),
    ("03", "preciseur", "opus", "reponses", "reponses"),
    ("04", "preciseur", "sonnet", "reponses", "reponses"),
    ("05", "preciseur", "fable", "reponses", "reponses"),
    ("06", "nommeur", "sonnet", "criteres", "criteres"),
    ("07", "nommeur", "fable", "criteres", "criteres"),
    ("08", "selecteur", "opus", "criteres", "criteres-retenus"),
    ("09", "definisseur", "sonnet", "grille", "grille"),
    ("10", "reconstructeur", "fable", "reponses", "reponses-depuis-grille"),
    ("11", "attaquant", "fable", "cas", "cas-limites"),
    ("12", "trancheur", "opus", "decisions", "decisions"),
    ("13", "trancheur", "sonnet", "decisions", "decisions"),
    ("14", "trancheur", "fable", "decisions", "decisions"),
    ("15", "producteur", "opus", "reecriture", "horizon-reecrit"),
    ("16", "juge", "sonnet", "verdicts", "verdicts"),
    ("17", "juge", "fable", "verdicts", "verdicts"),
    ("18", "reconstructeur", "sonnet", "reponses", "reponses-depuis-livrable"),
    ("19", "verificateur", "opus", "controles", "controles-echantillon"),
]
FORMATS = {
    "questions": ("questions", "liste", '{"seance": "aa", "questions": [{"id": "1", "mots_exacts": "…", "question": "…", "options": {"A": "…", "B": "…"}}]}'),
    "reponses": ("reponses", "liste", '{"seance": "aa", "reponses": [{"id": "A1", "choix": "B", "citation": "…", "confiance": 0.8}]}'),
    "criteres": ("criteres", "liste", '{"seance": "aa", "criteres": [{"nom": "…", "phrase_source": "…"}]}'),
    "grille": ("grille", "liste", '{"seance": "aa", "grille": [{"nom": "…", "question": "… ?", "preuve_attendue": "…"}]}'),
    "cas": ("cas", "liste", '{"seance": "aa", "cas": [{"id": "1", "nom": "…", "cas": "…", "lecture_1": "…", "lecture_2": "…", "options": {"A": "…", "B": "…"}}]}'),
    "decisions": ("decisions", "liste", '{"seance": "aa", "decisions": [{"id": "1", "choix": "A", "citation": "…"}]}'),
    "reecriture": ("phrases", "liste", '{"seance": "aa", "phrases": [{"texte": "…", "source": "…"}]}'),
    "verdicts": ("verdicts", "liste", '{"seance": "aa", "verdicts": [{"nom": "…", "oui": true, "citation": "…"}]}'),
    "controles": ("controles", "liste", '{"seance": "aa", "controles": [{"index": 0, "ajoute_du_sens": false, "explication": "…"}]}'),
}


# ---------- outils ----------

def norm(t):
    t = t.replace("’", "'").replace("«", '"').replace("»", '"').replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t).strip().lower()


def horizon():
    with open(HORIZON, encoding="utf-8") as f:
        return f.read()


def phrases_horizon():
    texte = re.sub(r"\s+", " ", horizon()).strip()
    return [p for p in re.split(r"(?<=[.!?])\s+", texte) if p]


def existe(citation, avec_reponses=False):
    ref = horizon() + (" " + texte_reponses() if avec_reponses and a_reponses() else "")
    return bool(citation) and norm(citation) in norm(ref)


def phrases_de(extrait):
    """Indices des phrases de l'horizon qui recouvrent un extrait cité."""
    n = norm(extrait)
    return {i for i, p in enumerate(phrases_horizon()) if n in norm(p) or norm(p) in n}


def lire_json(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def ecrire_json(nom, donnees):
    os.makedirs(DONNEES, exist_ok=True)
    with open(os.path.join(DONNEES, nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=1)


def donnee(nom):
    return lire_json(os.path.join(DONNEES, nom))


def sortie(num):
    e = next(e for e in ETAPES if e[0] == num)
    return os.path.join(RACINE, "etapes", f"{e[0]}-{e[1]}", "sortie", f"{SEANCE}_{e[0]}-{e[4]}.json")


def items(num):
    e = next(e for e in ETAPES if e[0] == num)
    return lire_json(sortie(num))[FORMATS[e[3]][0]]


def cout_total():
    total = 0.0
    with open(os.path.join(RACINE, "journal.csv"), encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            try:
                total += float(ligne["cout_usd"])
            except ValueError:
                pass
    return total


# ---------- init ----------

def init():
    os.makedirs(os.path.join(SOURCE, "formats"), exist_ok=True)
    shutil.copy(os.path.join(ATELIER_SRC, "exemple", "norme-nommage.md"), SOURCE)
    for nom, (cle, typ, exemple) in FORMATS.items():
        with open(os.path.join(SOURCE, "formats", nom + ".md"), "w", encoding="utf-8") as f:
            f.write(f"# Format {nom}\n\nUn objet JSON : `seance` (texte, « aa ») et `{cle}` ({typ}).\n"
                    f"Exemple : `{exemple}`\n\n```format\n"
                    + json.dumps({"type": "json", "champs": {"seance": "texte", cle: typ}}) + "\n```\n")
    contrat = {"seance": SEANCE, "etapes": [
        {"numero": n, "role": r, "entrees": [],
         "sortie": {"chemin": f"etapes/{n}-{r}/sortie/{SEANCE}_{n}-{c}.json", "format": fmt},
         "outils": ["Read", "Write(sortie/**)", "Edit(sortie/**)"]}
        for n, r, _, fmt, c in ETAPES]}
    with open(os.path.join(SOURCE, "contrat.json"), "w", encoding="utf-8") as f:
        json.dump(contrat, f, ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(ATELIER_SRC, "atelier.py"), "init", RACINE,
                    os.path.join(SOURCE, "contrat.json")], check=True)


# ---------- briefs (corps) ----------

COMMUN = ("Règles : tu travailles seul, sans contexte, sur le seul texte donné ici. Ne lis aucun autre "
          "fichier, ne cherche rien ailleurs. N'ajoute aucune exigence qui ne vient pas du texte. "
          "Tu es autorisé à écrire ton fichier de sortie sans demander. Toute citation doit être "
          "recopiée mot pour mot depuis le texte de l'horizon (un extrait continu, pas une paraphrase).\n\n")


def bloc_horizon():
    return "## Texte de l'horizon (mots de l'utilisateur, à ne pas modifier)\n\n<<<\n" + horizon().strip() + "\n>>>\n\n"


def bloc_questions(avec_mots=True):
    qs = donnee("questions.json")["questions"]
    lignes = []
    for q in qs:
        opts = " | ".join(f"{k} = {v}" for k, v in q["options"].items())
        mots = f" (mots : « {q['mots_exacts']} »)" if avec_mots else ""
        lignes.append(f"- {q['id']}{mots} : {q['question']} Options : {opts}")
    return "## Questions\n\n" + "\n".join(lignes) + "\n\n"


def bloc_precisions():
    p = donnee("precisions.json")
    lignes = [f"- {r['question']} → {r['reponse']}" for r in p["resolues"]]
    return ("## Précisions tranchées (3 modèles sur 3, citations vérifiées)\n\n"
            + ("\n".join(lignes) or "(aucune)") + "\n\n")


def bloc_grille():
    g = donnee("grille.json")["grille"]
    return "## Grille\n\n" + "\n".join(f"- {c['nom']} : {c['question']} (preuve : {c['preuve_attendue']})" for c in g) + "\n\n"


def bloc_jurisprudence():
    j = donnee("jurisprudence.json")["resolues"]
    return ("## Jurisprudence (cas limites tranchés 3 sur 3)\n\n"
            + ("\n".join(f"- {d['cas']} → {d['reponse']}" for d in j) or "(aucune)") + "\n\n")


def corps(num):
    if num in ("01", "02"):
        return (COMMUN + "Rôle : étape 1 du protocole, faire éclater le but. Tu produis des questions, "
                "jamais des réponses ; tu ne choisis rien.\n\n" + bloc_horizon()
                + "## Tâche\n\nRepère les mots ou passages de l'horizon qui admettent plusieurs sens "
                "(au plus 12, les plus lourds de conséquences pour la suite du projet). Pour chacun : "
                "`id` (1, 2, …), `mots_exacts` (extrait recopié mot pour mot), `question` (une question "
                "fermée), `options` : 2 à 4 lectures plausibles, clés A, B, C, D, chacune formulée avec "
                "les mots du texte autant que possible.\n")
    if num in ("03", "04", "05"):
        return (COMMUN + "Rôle : étape 2 du protocole, préciser le but à la place de l'utilisateur, "
                "à partir de ses seuls mots.\n\n" + bloc_horizon() + bloc_questions()
                + "## Tâche\n\nPour chaque question : `id`, `choix` (la lettre que le reste du texte "
                "appuie, ou « aucune » si le texte ne permet pas de trancher), `citation` (un extrait "
                "mot pour mot qui appuie ton choix, pris dans une AUTRE phrase que celle des mots "
                "ambigus ; reformuler la phrase ambiguë ne prouve rien), `confiance` (0 à 1). "
                "Préfère « aucune » à un choix deviné.\n")
    if num in ("06", "07"):
        return (COMMUN + "Rôle : étape 3 du protocole, nommer. L'horizon sera réécrit en un texte plus "
                "précis ; tu proposes les critères qu'une bonne réécriture doit respecter pour rester "
                "fidèle au sens.\n\n" + bloc_horizon() + bloc_precisions()
                + "## Tâche\n\nPropose au plus 12 critères. Chacun : `nom` (2 à 5 mots, en kebab-case) "
                "et `phrase_source` (extrait mot pour mot de l'horizon dont il découle). Couvre "
                "l'ensemble du texte, pas seulement le début.\n")
    if num == "08":
        props = donnee("criteres-proposes.json")["criteres"]
        return (COMMUN + "Rôle : étape 3, sélectionner les noms. Deux agents ont proposé des critères.\n\n"
                + bloc_horizon() + "## Propositions\n\n"
                + "\n".join(f"- {c['nom']} (source : « {c['phrase_source']} »)" for c in props)
                + "\n\n## Tâche\n\nRetiens au plus 12 critères (fusionne les doublons, garde ceux qui "
                "couvrent des passages différents). Recopie `nom` et `phrase_source` tels quels.\n")
    if num == "09":
        noms = donnee("noms.json")["criteres"]
        return (COMMUN + "Rôle : étape 4, définir la grille oui/non.\n\n" + bloc_horizon()
                + "## Noms retenus\n\n" + "\n".join(f"- {c['nom']} (source : « {c['phrase_source']} »)" for c in noms)
                + "\n\n## Tâche\n\nPour CHAQUE nom, exactement une entrée : `nom` (recopié tel quel), "
                "`question` (une question fermée, oui ou non, qui finit par « ? », posée sur l'horizon "
                "réécrit), `preuve_attendue` (ce qu'un juge doit citer pour répondre oui).\n")
    if num == "10":
        return (COMMUN.replace("depuis le texte de l'horizon", "depuis la grille")
                + "Rôle : test de reconstruction. Tu ne vois PAS l'horizon : seulement une grille "
                "de critères tirée de lui. Déduis ce que l'horizon voulait dire.\n\n" + bloc_grille()
                + bloc_questions(avec_mots=False)
                + "## Tâche\n\nPour chaque question : `id`, `choix` (la lettre que la grille appuie, ou "
                "« aucune » si la grille ne dit rien), `citation` (extrait de la grille), `confiance`.\n")
    if num == "11":
        return (COMMUN + "Rôle : étape 5, attaquer. Tu es l'adversaire de la grille.\n\n"
                + bloc_horizon() + bloc_grille()
                + "## Tâche\n\nFabrique au plus 8 cas limites concrets : une réécriture possible de "
                "l'horizon pour laquelle un critère de la grille autorise deux réponses plausibles. "
                "Chaque cas : `id`, `nom` (le critère visé), `cas` (la situation concrète), "
                "`lecture_1`, `lecture_2`, `options` (A, B, … : les façons de trancher). Pas de doublons.\n")
    if num in ("12", "13", "14"):
        cas = donnee("cas.json")["cas"]
        return (COMMUN + "Rôle : étape 6, trancher les cas limites à la place de l'utilisateur, à "
                "partir de ses seuls mots.\n\n" + bloc_horizon() + "## Cas limites\n\n"
                + "\n".join(f"- {c['id']} [{c['nom']}] {c['cas']} Lecture 1 : {c['lecture_1']} "
                            f"Lecture 2 : {c['lecture_2']} Options : "
                            + " | ".join(f"{k} = {v}" for k, v in c["options"].items()) for c in cas)
                + "\n\n## Tâche\n\nPour chaque cas : `id`, `choix` (la lettre que l'horizon appuie, ou "
                "« aucune »), `citation` (extrait mot pour mot de l'horizon qui appuie le choix). "
                "Préfère « aucune » à un choix deviné.\n")
    if num == "15":
        p = donnee("precisions.json")
        return (COMMUN + "Rôle : étape 7, exécuter. Réécris l'horizon pour qu'il soit précis, sans "
                "rien ajouter que l'utilisateur n'a pas dit.\n\n" + bloc_horizon() + bloc_precisions()
                + (bloc_reponses() if a_reponses() else
                   "## Ambiguïtés restées ouvertes (ne pas trancher : les signaler telles quelles)\n\n"
                   + ("\n".join(f"- {o['question']}" for o in p["ouvertes"]) or "(aucune)") + "\n\n")
                + bloc_jurisprudence() + bloc_grille()
                + "## Tâche\n\nÉcris l'horizon réécrit comme une suite de phrases, à la première "
                "personne (c'est l'utilisateur qui parle), dans l'ordre de ses idées. Garde ses mots "
                "dès que possible. Chaque phrase : `texte` et `source` (extrait mot pour mot de "
                "l'horizon dont elle vient). Chaque phrase de l'horizon doit être reprise par au moins "
                "une phrase réécrite, sauf les répétitions pures. Une phrase sans source n'est pas permise.\n"
                + ("Une phrase qui vient d'une réponse de l'utilisateur a pour `source` un extrait mot "
                   "pour mot de cette réponse.\n" if a_reponses() else "")
                + bloc_correction())
    if num in ("16", "17"):
        return (COMMUN + "Rôle : étape 8, juger. Tu ne vois pas comment le livrable a été fait.\n\n"
                + bloc_horizon() + bloc_reponses() + bloc_grille() + "## Livrable : horizon réécrit\n\n<<<\n"
                + texte_reecrit() + "\n>>>\n\n## Tâche\n\nPour chaque critère de la grille : `nom`, "
                "`oui` (vrai ou faux), `citation` (extrait mot pour mot du livrable ou de l'horizon "
                "qui prouve ta réponse).\n")
    if num == "18":
        return (COMMUN.replace("depuis le texte de l'horizon", "depuis le texte donné")
                + "Rôle : test de reconstruction. Tu ne vois que ce texte.\n\n## Texte\n\n<<<\n"
                + texte_reecrit() + "\n>>>\n\n" + bloc_questions(avec_mots=False)
                + "## Tâche\n\nPour chaque question : `id`, `choix` (la lettre que le texte appuie, "
                "ou « aucune »), `citation` (extrait du texte), `confiance`.\n")
    if num == "19":
        ech = donnee("echantillon.json")["echantillon"]
        return (COMMUN + "Rôle : étape 9, contrôler un échantillon tiré au sort par script.\n\n"
                + bloc_horizon() + bloc_reponses() + "## Échantillon\n\n"
                + "\n".join(f"- index {e['index']} : « {e['texte']} » (source déclarée : « {e['source']} »)" for e in ech)
                + "\n\n## Tâche\n\nPour chaque phrase : `index`, `ajoute_du_sens` (vrai si elle dit "
                "quelque chose que ni l'horizon ni les réponses de l'utilisateur ne disent, ou le déforme), `explication` (une phrase).\n")
    raise SystemExit(f"étape inconnue {num}")


def bloc_correction():
    chemin = os.path.join(DONNEES, "correction.json")
    if not os.path.exists(chemin):
        return ""
    return ("\n## Correction (tour 2, étape 10)\n\nUn test à l'aveugle montre qu'une première réécriture "
            "n'a pas rendu lisibles ces réponses de l'utilisateur. Rends chacune explicite dans le texte, avec ses mots "
            "(sans rien préciser de plus) :\n\n"
            + "\n".join(f"- « {p} »" for p in donnee("correction.json")["passages"]) + "\n")


def a_reponses():
    return os.path.exists(os.path.join(DONNEES, "reponses-utilisateur.json"))


def texte_reponses():
    with open(os.path.join(ICI, "reponses.md"), encoding="utf-8") as f:
        return f.read().split("---", 1)[1].strip()


def bloc_reponses():
    if not a_reponses():
        return ""
    r = donnee("reponses-utilisateur.json")["reponses"]
    return ("## Réponses de l'utilisateur aux ambiguïtés (étape 2 : ses mots, ils font foi)\n\n"
            "Ce sont ses mots bruts. Il dit lui-même que c'est « une esquisse » qui « va se préciser ». "
            "Ce qu'il dit « à définir » reste à définir : ne le précise pas à sa place.\n\n"
            + "\n".join(f"- Q{x['n']}. {x['question']}"
                        + (f" (options proposées : {x['options']})" if x["options"] else "")
                        + f"\n  Réponse : <<< {x['reponse']} >>>" for x in r) + "\n\n")


def texte_reecrit():
    return "\n".join(p["texte"] for p in donnee("reecriture.json")["phrases"])


def preparer(num):
    e = next(e for e in ETAPES if e[0] == num)
    chemin = os.path.join(RACINE, "etapes", f"{e[0]}-{e[1]}", "brief.md")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(FIN_ENTETE + "\n\n" + corps(num))


# ---------- contrôles par script ----------

def controle(num):
    """Renvoie un résumé ; écrit les agrégats dans donnees/."""
    if num == "02":
        qs, rejet = [], []
        for n, lettre in (("01", "A"), ("02", "B")):
            for q in items(n):
                q = dict(q, id=f"{lettre}{q['id']}")
                ok = existe(q.get("mots_exacts", "")) and isinstance(q.get("options"), dict) \
                    and 2 <= len(q["options"]) <= 4
                (qs if ok else rejet).append(q)
        ecrire_json("questions.json", {"questions": qs, "rejetees": rejet})
        return f"{len(qs)} questions gardées, {len(rejet)} rejetées (mots absents ou options)"
    if num == "05":
        qs = {q["id"]: q for q in donnee("questions.json")["questions"]}
        rep = {n: {r["id"]: r for r in items(n)} for n in ("03", "04", "05")}
        resolues, ouvertes = [], []
        for i, q in qs.items():
            rs = [rep[n].get(i, {}) for n in ("03", "04", "05")]
            choix = [str(r.get("choix", "")).strip().upper() for r in rs]
            amb = phrases_de(q["mots_exacts"])
            cit_ok = [existe(r.get("citation", "")) and not (phrases_de(r["citation"]) <= amb) for r in rs]
            if len(set(choix)) == 1 and choix[0] in q["options"] and all(cit_ok):
                resolues.append({"id": i, "question": q["question"], "lettre": choix[0],
                                 "reponse": q["options"][choix[0]],
                                 "citations": [r["citation"] for r in rs]})
            else:
                ouvertes.append({"id": i, "question": q["question"], "options": q["options"],
                                 "choix": choix, "citations_valides": cit_ok})
        ecrire_json("precisions.json", {"resolues": resolues, "ouvertes": ouvertes})
        return f"{len(resolues)} tranchées 3/3, {len(ouvertes)} ouvertes"
    if num == "07":
        props = [c for n in ("06", "07") for c in items(n)]
        ok = [c for c in props if existe(c.get("phrase_source", ""))]
        ecrire_json("criteres-proposes.json", {"criteres": ok, "rejetes": [c for c in props if c not in ok]})
        return f"{len(ok)} critères proposés avec source, {len(props) - len(ok)} rejetés"
    if num == "08":
        ret = items("08")
        ok = [c for c in ret if existe(c.get("phrase_source", ""))]
        couvertes = set().union(*[phrases_de(c["phrase_source"]) for c in ok]) if ok else set()
        trous = [p for i, p in enumerate(phrases_horizon()) if i not in couvertes]
        ecrire_json("noms.json", {"criteres": ok, "rejetes": [c for c in ret if c not in ok],
                                  "phrases_non_couvertes": trous})
        return (f"{len(ok)} noms retenus, {len(ret) - len(ok)} rejetés ; couverture : "
                f"{len(phrases_horizon()) - len(trous)}/{len(phrases_horizon())} phrases")
    if num == "09":
        g = items("09")
        noms = [c["nom"] for c in donnee("noms.json")["criteres"]]
        forme = [c.get("nom") for c in g if not str(c.get("question", "")).strip().endswith("?")
                 or not str(c.get("preuve_attendue", "")).strip()]
        gn = [c.get("nom") for c in g]
        bij = sorted(gn) == sorted(noms) and len(set(gn)) == len(gn)
        ecrire_json("grille.json", {"grille": g, "forme_fautive": forme, "bijection": bij})
        return f"{len(g)} critères ; forme fautive : {forme or 'aucune'} ; bijection noms ↔ critères : {bij}"
    if num in ("10", "18"):
        # Référence = majorité (2 ou 3 sur 3) des préciseurs sur l'original, « AUCUNE » compris.
        if num == "18" and a_reponses():
            # Référence = les lettres données par l'utilisateur lui-même.
            ref = donnee("reponses-utilisateur.json")["reference_lettres"]
            rep = {r["id"]: str(r.get("choix", "")).strip().upper() or "AUCUNE" for r in items(num)}
            detail = {i: {"attendu": ls, "obtenu": rep.get(i, "AUCUNE")} for i, ls in ref.items()}
            ok = sum(d["obtenu"] in d["attendu"] for d in detail.values())
            perte = sum(d["obtenu"] == "AUCUNE" for d in detail.values())
            ecrire_json("reconstruction-livrable.json", {"detail": detail, "identiques": ok, "ajouts": 0,
                        "pertes": perte, "contraires": len(ref) - ok - perte, "total": len(ref)})
            return f"sur {len(ref)} réponses à lettre de l'utilisateur : {ok} retrouvées, {perte} perdues, {len(ref) - ok - perte} contraires"
        p = donnee("precisions.json")
        ref = {r["id"]: r["lettre"] for r in p["resolues"]}
        for o in p["ouvertes"]:
            top = max(set(o["choix"]), key=o["choix"].count)
            if o["choix"].count(top) >= 2:
                ref[o["id"]] = top
        rep = {r["id"]: str(r.get("choix", "")).strip().upper() or "AUCUNE" for r in items(num)}
        detail = {i: {"attendu": l, "obtenu": rep.get(i, "AUCUNE")} for i, l in ref.items()}
        meme = sum(d["attendu"] == d["obtenu"] for d in detail.values())
        ajout = sum(d["attendu"] == "AUCUNE" and d["obtenu"] != "AUCUNE" for d in detail.values())
        perte = sum(d["attendu"] != "AUCUNE" and d["obtenu"] == "AUCUNE" for d in detail.values())
        contraire = len(ref) - meme - ajout - perte
        nom = "reconstruction-grille.json" if num == "10" else "reconstruction-livrable.json"
        ecrire_json(nom, {"detail": detail, "identiques": meme, "ajouts": ajout, "pertes": perte,
                          "contraires": contraire, "total": len(ref)})
        return (f"sur {len(ref)} questions à majorité : {meme} identiques, {ajout} sens ajoutés, "
                f"{perte} sens perdus, {contraire} contraires")
    if num == "11":
        cas = [c for c in items("11") if isinstance(c.get("options"), dict) and len(c["options"]) >= 2]
        ecrire_json("cas.json", {"cas": cas})
        return f"{len(cas)} cas limites"
    if num == "14":
        cas = {c["id"]: c for c in donnee("cas.json")["cas"]}
        rep = {n: {str(r["id"]): r for r in items(n)} for n in ("12", "13", "14")}
        res, ouv = [], []
        for i, c in cas.items():
            rs = [rep[n].get(str(i), {}) for n in ("12", "13", "14")]
            choix = [str(r.get("choix", "")).strip().upper() for r in rs]
            if len(set(choix)) == 1 and choix[0] in c["options"] and all(existe(r.get("citation", "")) for r in rs):
                res.append({"id": i, "cas": c["cas"], "reponse": c["options"][choix[0]]})
            else:
                ouv.append({"id": i, "cas": c["cas"], "choix": choix})
        ecrire_json("jurisprudence.json", {"resolues": res, "ouvertes": ouv})
        return f"{len(res)} cas tranchés 3/3, {len(ouv)} ouverts"
    if num == "15":
        ph = items("15")
        sans = [p for p in ph if not existe(p.get("source", ""), True)]
        couvertes = set().union(*[phrases_de(p["source"]) for p in ph if p not in sans]) if ph else set()
        trous = [p for i, p in enumerate(phrases_horizon()) if i not in couvertes]
        ecrire_json("reecriture.json", {"phrases": ph, "sources_absentes": sans, "phrases_non_reprises": trous})
        return (f"{len(ph)} phrases, {len(sans)} à source introuvable ; reprise : "
                f"{len(phrases_horizon()) - len(trous)}/{len(phrases_horizon())} phrases de l'horizon")
    if num == "17":
        lv = norm(texte_reecrit() + " " + horizon() + (" " + texte_reponses() if a_reponses() else ""))
        v = {n: {x["nom"]: x for x in items(n)} for n in ("16", "17")}
        noms = [c["nom"] for c in donnee("grille.json")["grille"]]
        accord, desaccords, non, cit_fausses = 0, [], [], 0
        for nom in noms:
            a, b = v["16"].get(nom, {}), v["17"].get(nom, {})
            cit_fausses += sum(1 for x in (a, b) if norm(x.get("citation", "")) not in lv)
            if a.get("oui") == b.get("oui"):
                accord += 1
                if a.get("oui") is False:
                    non.append(nom)
            else:
                desaccords.append(nom)
        ech = random.Random(hashlib.sha256(texte_reecrit().encode()).hexdigest())
        ph = donnee("reecriture.json")["phrases"]
        idx = sorted(ech.sample(range(len(ph)), min(5, len(ph))))
        ecrire_json("echantillon.json", {"echantillon": [dict(ph[i], index=i) for i in idx]})
        ecrire_json("jugement.json", {"accord": accord, "total": len(noms), "desaccords": desaccords,
                                      "non_unanimes": non, "citations_introuvables": cit_fausses})
        return (f"accord {accord}/{len(noms)} ; non à l'unanimité : {non or 'aucun'} ; désaccords : "
                f"{desaccords or 'aucun'} ; citations introuvables : {cit_fausses}")
    if num == "19":
        c = items("19")
        ajouts = [x for x in c if x.get("ajoute_du_sens")]
        ecrire_json("controle-echantillon.json", {"controles": c, "ajouts": len(ajouts)})
        return f"échantillon : {len(ajouts)}/{len(c)} phrases ajoutent du sens (attendu : 0)"
    return ""


def run(nums):
    for num in nums:
        if cout_total() >= PLAFOND:
            raise SystemExit(f"plafond {PLAFOND} $ atteint ({cout_total():.2f} $)")
        e = next(e for e in ETAPES if e[0] == num)
        preparer(num)
        env = dict(os.environ, ATELIER_AGENT=f"{CLAUDE} --model {MODELES[e[2]]}")
        r = subprocess.run([sys.executable, os.path.join(RACINE, "atelier.py"), "lancer", RACINE, num],
                           env=env, capture_output=True, text=True, encoding="utf-8")
        print(r.stdout.strip(), r.stderr.strip()[-300:])
        if "[OK]" not in r.stdout:
            raise SystemExit(f"arrêt à l'étape {num}")
        try:
            print("   contrôle :", controle(num))
        except (KeyError, TypeError, AttributeError, ValueError) as ex:
            raise SystemExit(f"contrôle {num} impossible : {ex!r}")
        print(f"   coût cumulé : {cout_total():.2f} $")


def rendre():
    p, j = donnee("precisions.json"), donnee("jurisprudence.json")
    jg, rl = donnee("jugement.json"), donnee("reconstruction-livrable.json")
    rg, ce = donnee("reconstruction-grille.json"), donnee("controle-echantillon.json")
    rw = donnee("reecriture.json")
    out = ["# Horizon réécrit après le protocole IA (séance AA, 2026-12-05)", "",
           "Source : `horizon/2026-12-05.md` (mots de l'utilisateur, inchangé). Ce texte est une "
           "réécriture produite par des agents ; ce n'est pas un horizon gravé.", "",
           "## Horizon réécrit", ""]
    out += [ph["texte"] for ph in rw["phrases"]]
    out += ["", "## Ambiguïtés", ""]
    if a_reponses():
        out.append(f"Les {len(p['ouvertes'])} ambiguïtés (fusionnées en 14 questions) ont reçu tes réponses, "
                   "mot pour mot dans `reponses.md` ; ce texte les intègre. Restent les cas limites ci-dessous.")
    else:
        for o in p["ouvertes"]:
            out.append(f"- {o['question']} " + " / ".join(f"{k} : {v}" for k, v in o["options"].items())
                       + f" (votes : {', '.join(o['choix'])})")
    for o in j["ouvertes"]:
        out.append(f"- Cas limite : {o['cas']} (votes : {', '.join(o['choix'])})")
    out += ["", "## Mesures", "",
            f"- Précisions tranchées sans toi (3 sur 3, citation d'une autre phrase) : {len(p['resolues'])} ; ouvertes : {len(p['ouvertes'])}.",
            f"- Cas limites tranchés 3 sur 3 : {len(j['resolues'])} ; ouverts : {len(j['ouvertes'])}.",
            f"- Sens gardé par la grille (reconstruction à l'aveugle, référence = majorité des modèles sur l'original) : {rg['identiques']}/{rg['total']} identiques, {rg['ajouts']} sens ajoutés, {rg['pertes']} perdus, {rg['contraires']} contraires.",
            (f"- Sens gardé par ce texte (reconstruction à l'aveugle, référence = tes lettres) : {rl['identiques']}/{rl['total']} retrouvées, {rl['pertes']} silences, {rl['contraires']} contraires."
             if a_reponses() else
             f"- Sens gardé par ce texte (même test) : {rl['identiques']}/{rl['total']} identiques, {rl['ajouts']} sens ajoutés, {rl['pertes']} perdus, {rl['contraires']} contraires."),
            f"- Phrases de l'horizon non reprises : {len(rw['phrases_non_reprises'])} ; phrases à source introuvable : {len(rw['sources_absentes'])}.",
            f"- Juges : accord {jg['accord']}/{jg['total']}, non unanimes : {', '.join(jg['non_unanimes']) or 'aucun'}, désaccords : {', '.join(jg['desaccords']) or 'aucun'}.",
            f"- Échantillon tiré au sort : {ce['ajouts']}/{len(ce['controles'])} phrases ajoutent du sens (attendu écrit avant : 0).",
            f"- Coût total : {cout_total():.2f} $.", "",
            "## Traçabilité (chaque phrase → sa source)", ""]
    out += [f"{i + 1}. « {ph['texte']} » ← « {ph['source']} »" for i, ph in enumerate(rw["phrases"])]
    with open(os.path.join(ICI, "horizon-reecrit.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("horizon-reecrit.md écrit")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "init":
        init()
    elif cmd == "run":
        run(sys.argv[2:])
    elif cmd == "rendre":
        rendre()
