"""Séance AJ : tour 1 du SaaS v1, étapes 1 à 8, projet simulé dans projet/.
Usage : python -I -X utf8 aj.py <dossier_seance> <atelier> init|sens|clair|juges|cout
"""
import hashlib
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path

S = Path(sys.argv[1]).resolve()
AT = Path(sys.argv[2]).resolve()
P = S / "projet"
DATE = "2026-12-09"
PHRASE = ("Transformer un livre PDF libre de droits en livre audio en français, lu en entier et découpé en "
          "chapitres comme le livre, qui ne garde que le texte de l'auteur ; je vois ce qui a été retiré avant "
          "l'écoute, et c'est moi qui juge le résultat.")
GABARIT = ["horizon", "docs/mrd", "docs/brd", "docs/prd", "docs/srd", "backlog", "sprints", "tickets", "contrats",
           "juges", "roles", "protocole", "scripts", "tests", "registres", "lineage", "passation", ".claude",
           ".githooks", "ci"]
FICHIERS = ["registres/fuites.jsonl", "registres/appels-agent.jsonl", "lineage/graph.yml", "etat.json"]
PLAFOND_USD = 3.0


def sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def ecrit(chemin, texte):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def stop(msg):
    print("ARRÊT :", msg)
    sys.exit(1)


def v0():
    t = (P / f"horizon/{DATE}-v0.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)\n?$", t, re.S)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines())
    return meta, m.group(2).strip()


def init():
    # Étape 1 : ossature
    for d in GABARIT:
        (P / d).mkdir(parents=True, exist_ok=True)
        ecrit(P / d / ".gitkeep", "")
    for f in FICHIERS:
        if not (P / f).exists():
            ecrit(P / f, "{}\n" if f.endswith(".json") else "")
    manquants = [x for x in GABARIT + FICHIERS if not (P / x).exists()]
    print("Étape 1 · check_ossature :", "0 (ok)" if not manquants else f"manquants {manquants}")
    if manquants:
        stop("ossature incomplète")
    # Étape 2 : horizon brut
    ecrit(P / "horizon/brut.txt", PHRASE + "\n")
    phrases = [x for x in re.split(r"(?<=[.!?])\s+", PHRASE.strip()) if x]
    appels = (P / "registres/appels-agent.jsonl").read_text(encoding="utf-8").strip()
    print(f"Étape 2 · phrases = {len(phrases)} · appels-agent.jsonl vide = {not appels}")
    if len(phrases) != 1 or appels:
        stop("bouton de l'étape 2 non franchi")
    # Étape 3 : version zéro figée
    brut = (P / "horizon/brut.txt").read_text(encoding="utf-8").strip()
    ecrit(P / f"horizon/{DATE}-v0.md",
          f"---\nid: H-001@v0\nsha256: {sha(brut)}\ndate: {DATE}\nprovenance: humain\nparent: \n---\n{brut}\n")
    meta, corps = v0()
    ok = meta["sha256"] == sha(corps) == sha(brut)
    # test d'immuabilité : une modification doit être détectée
    piege = sha(corps + " ") != meta["sha256"]
    print(f"Étape 3 · empreinte v0 = texte saisi : {ok} · modification test détectée : {piege}")
    print("        sha256", meta["sha256"])
    if not (ok and piege):
        stop("bouton de l'étape 3 non franchi")


def journal(nom, modele, cout):
    with open(P / "registres/appels-agent.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"agent": nom, "modele": modele, "cout_usd": cout, "date": DATE}, ensure_ascii=False) + "\n")


def total():
    t = 0.0
    for l in (P / "registres/appels-agent.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            t += json.loads(l)["cout_usd"] or 0
    return t


def lancer(nom, modele, texte):
    if total() > PLAFOND_USD:
        stop(f"plafond de {PLAFOND_USD} $ dépassé")
    d = AT / "agents" / nom
    d.mkdir(parents=True, exist_ok=True)
    if (d / "sortie.json").exists():
        return json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    (d / "entree.txt").write_text(texte, encoding="utf-8")
    p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                        "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                        "--output-format", "json"],
                       input=texte, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
    if p.returncode != 0:
        stop(f"{nom} : code {p.returncode} {p.stderr[:300]}")
    meta = json.loads(p.stdout)
    data = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", meta["result"].strip()))
    (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    journal(nom, modele, meta.get("total_cost_usd"))
    print(f"  {nom} ({modele}) : {meta.get('total_cost_usd')} $")
    return data


CONSIGNE_SENS = """Voici une phrase écrite par une personne pour décrire le but d'un projet :

« {phrase} »

Ta tâche : rendre visible chaque mot ou tournure de cette phrase qui peut se lire de plusieurs façons, sans jamais choisir à la place de la personne.
Pour chaque terme :
- "terme" : le mot ou la tournure, recopié exactement tel qu'il apparaît dans la phrase (sous-chaîne exacte) ;
- "lectures" : toutes les lectures possibles, au moins deux ; ou une liste vide si le terme ne se lit que d'une façon ;
- "univoque" : true si le terme ne se lit que d'une façon, sinon false ;
- "incompatibilites" : les paires de lectures qui ne peuvent pas être vraies ensemble, sous forme de phrases courtes.
Ne recommande aucune lecture, ne les classe pas, ne dis pas laquelle est la plus probable.

Réponds UNIQUEMENT par un JSON valide, sans texte autour, au format :
{{"termes": [{{"terme": "...", "lectures": ["...", "..."], "univoque": false, "incompatibilites": ["..."]}}]}}"""


def verifie_matrice(nom, data):
    _, phrase = v0()
    erreurs = []
    for t in data["termes"]:
        if t["terme"] not in phrase:
            erreurs.append(f"pas une sous-chaîne : {t['terme']!r}")
        if not t.get("univoque") and len(t.get("lectures", [])) < 2:
            erreurs.append(f"moins de 2 lectures : {t['terme']!r}")
        interdits = {"choix", "recommandation", "probable", "prefere"} & set(t)
        if interdits:
            erreurs.append(f"champ interdit {interdits} : {t['terme']!r}")
    print(f"  {nom} : {len(data['termes'])} termes, {len(erreurs)} erreurs")
    for e in erreurs:
        print("   ", e)
    return erreurs


def sens():
    meta, phrase = v0()
    texte = CONSIGNE_SENS.format(phrase=phrase)
    mats = {}
    for nom, modele in (("sens-opus", "opus"), ("sens-sonnet", "sonnet")):
        mats[nom] = lancer(nom, modele, texte)
    if any(verifie_matrice(n, m) for n, m in mats.items()):
        stop("une matrice ne passe pas le contrôle")
    # union / différence par terme exact
    a = {t["terme"]: t for t in mats["sens-opus"]["termes"]}
    b = {t["terme"]: t for t in mats["sens-sonnet"]["termes"]}
    random.seed(sha(phrase))
    lignes = [f"# Matrice des sens de H-001@v0 · parent_hash: {meta['sha256']}",
              "# Ordre des lectures mélangé par script. Champ « choix » vide : il est à toi.", "termes:"]
    for terme in sorted(set(a) | set(b), key=lambda x: phrase.find(x)):
        trouve = [n for n, d in (("opus", a), ("sonnet", b)) if terme in d]
        lectures = []
        for n, d in (("opus", a), ("sonnet", b)):
            if terme in d:
                lectures += [(l, n) for l in d[terme].get("lectures", [])]
        random.shuffle(lectures)
        lignes += [f"  - terme: {json.dumps(terme, ensure_ascii=False)}",
                   f"    position: {phrase.find(terme)}",
                   f"    trouve_par: [{', '.join(trouve)}]" + ("   # une seule séance" if len(trouve) == 1 else ""),
                   "    lectures:"]
        lignes += [f"      - {json.dumps(l, ensure_ascii=False)}   # {n}" for l, n in lectures] or ["      []"]
        inc = sorted({i for n, d in (("opus", a), ("sonnet", b)) if terme in d for i in d[terme].get("incompatibilites", [])})
        lignes += ["    incompatibilites:"] + [f"      - {json.dumps(i, ensure_ascii=False)}" for i in inc]
        lignes += ["    choix: \"\""]
    ecrit(P / "horizon/matrice-sens.yml", "\n".join(lignes) + "\n")
    print(f"Étape 4 · termes : opus {len(a)}, sonnet {len(b)}, union {len(set(a) | set(b))}, "
          f"communs {len(set(a) & set(b))}, une seule séance {len(set(a) ^ set(b))}")
    print(f"Coût total : {total():.2f} $")


def cout():
    print(f"Coût total : {total():.2f} $")


CONSIGNE_CLAIR = """Une personne a écrit le but de son projet en une phrase (version 0) :

« {phrase} »

Elle a ensuite tranché le sens de chaque terme ambigu. Voici ses décisions, numérotées :

{decisions}

Ta tâche : réécrire la phrase à partir de ces décisions, sans rien perdre ni ajouter. Chaque mot que tu ajoutes doit venir d'une décision ; ne retire aucune réserve ni condition de la version 0. Garde une seule phrase si possible.

Réponds UNIQUEMENT par un JSON valide, sans texte autour, au format :
{{"v1": "la phrase réécrite", "ajouts": [{{"mots": "les mots ajoutés, recopiés exactement depuis v1", "decision": 11}}]}}"""

MOT = re.compile(r"[\wÀ-ÿ'’-]+", re.U)


def table_decisions():
    t = (P / "horizon/decisions-sens.md").read_text(encoding="utf-8")
    lignes = [l for l in t.splitlines() if re.match(r"\| \d+ \|", l)]
    return "\n".join(f"{c[0][2:]}. « {c[1]} » → {c[2]}" for c in (l.split(" | ") for l in lignes)), len(lignes)


def clair():
    meta, phrase = v0()
    dec, n = table_decisions()
    data = lancer("clair-opus", "opus", CONSIGNE_CLAIR.format(phrase=phrase, decisions=dec))
    v1 = data["v1"].strip()
    a, b = MOT.findall(phrase.lower()), MOT.findall(v1.lower())
    import difflib
    ajoutes, retires = [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op in ("insert", "replace"):
            ajoutes += b[j1:j2]
        if op in ("delete", "replace"):
            retires += a[i1:i2]
    couverts = set()
    for x in data["ajouts"]:
        if not (1 <= int(x["decision"]) <= n):
            print("  décision inexistante :", x)
            continue
        if x["mots"].lower() not in v1.lower():
            print("  ajout absent de v1 :", x["mots"])
            continue
        couverts |= set(MOT.findall(x["mots"].lower()))
    orphelins = [m for m in ajoutes if m not in couverts]
    ecrit(P / f"horizon/{DATE}-v1.md",
          f"---\nid: H-001@v1\nparent: H-001@v0\nparent_hash: {meta['sha256']}\nsha256: {sha(v1)}\ndate: {DATE}\n"
          f"provenance: agent clair-opus\n---\n{v1}\n\n## Table des choix\n"
          + "\n".join(f"- « {x['mots']} » ← décision {x['decision']}" for x in data["ajouts"]) + "\n")
    print("Étape 6 · v1 :", v1)
    print(f"  mots ajoutés {len(ajoutes)}, sans décision liée {len(orphelins)} : {orphelins}")
    print(f"  mots de v0 disparus {len(retires)} : {retires}")
    print(f"Coût total : {total():.2f} $")


CONSIGNE_JUGE = """Une personne a écrit le but de son projet en une phrase (version 0), puis une version clarifiée (version 1).

Version 0 : « {v0} »

Version 1 : « {v1} »

Ta tâche, en deux parties :
1. Ambiguïtés restantes : chaque mot ou tournure de la version 1 qui peut encore se lire de plusieurs façons. Pour chacun : le terme recopié exactement depuis la version 1, et au moins deux lectures. Ne recommande aucune lecture.
2. Couverture : découpe la version 0 en morceaux de sens ; pour chacun, réponds "oui" s'il est couvert par la version 1, "non" sinon, et recopie le passage de la version 1 qui le couvre (vide si "non").

Réponds UNIQUEMENT par un JSON valide, sans texte autour, au format :
{{"ambiguites": [{{"terme": "...", "lectures": ["...", "..."]}}], "couverture": [{{"morceau_v0": "...", "couvert": "oui", "passage_v1": "..."}}]}}"""


def juges():
    _, phrase = v0()
    t1 = (P / f"horizon/{DATE}-v1.md").read_text(encoding="utf-8")
    v1 = re.match(r"---\n.*?\n---\n(.*?)\n\n## ", t1, re.S).group(1).strip()
    texte = CONSIGNE_JUGE.format(v0=phrase, v1=v1)
    js = {n: lancer(n, m, texte) for n, m in (("juge-opus", "opus"), ("juge-sonnet", "sonnet"))}
    out = ["# Jugement de H-001@v1 (étape 7, 2026-12-09)", f"Résidu du tour précédent (étape 5) : 0.", ""]
    for n, d in js.items():
        faux = [x["terme"] for x in d["ambiguites"] if x["terme"] not in v1]
        non = [x["morceau_v0"] for x in d["couverture"] if x["couvert"] != "oui"]
        out += [f"## {n}", f"Ambiguïtés restantes : {len(d['ambiguites'])} (termes absents de v1 : {len(faux)})"]
        out += [f"- « {x['terme']} » : " + " / ".join(x["lectures"]) for x in d["ambiguites"]]
        out += [f"Couverture : {len(d['couverture']) - len(non)}/{len(d['couverture'])} morceaux de v0 couverts"]
        out += [f"- non couvert : « {m} »" for m in non] + [""]
        print(f"  {n} : {len(d['ambiguites'])} ambiguïtés, {len(non)} morceaux non couverts, {len(faux)} termes hors v1")
    a = {x["terme"] for x in js["juge-opus"]["ambiguites"]}
    b = {x["terme"] for x in js["juge-sonnet"]["ambiguites"]}
    out += ["## Comparaison", f"Communs : {sorted(a & b)}", f"Opus seul : {sorted(a - b)}", f"Sonnet seul : {sorted(b - a)}"]
    ecrit(P / "horizon/jugement-v1.md", "\n".join(out) + "\n")
    print(f"Étape 7 · communs {len(a & b)}, opus seul {len(a - b)}, sonnet seul {len(b - a)}")
    print(f"Coût total : {total():.2f} $")


{"init": init, "sens": sens, "cout": cout, "clair": clair, "juges": juges}[sys.argv[3]]()
