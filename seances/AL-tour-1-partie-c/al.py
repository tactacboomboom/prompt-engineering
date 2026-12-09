"""Séance AL : tour 1 du SaaS v1, partie C (étapes 11 à 18), projet simulé dans AJ/projet.
Usage : python -I -X utf8 al.py <racine_prompt_engineering> <commande> [args]
Étape 11 : question | reponse | etat
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

R = Path(sys.argv[1]).resolve()
P = R / "seances/AJ-tour-1-etapes-1-a-8/projet"
AT = Path.home() / "ateliers/AL-tour1"
DATE = "2026-12-09"
PLAFOND_AGENTS_USD = 3.50  # arrêt annoncé, relevé de 2,50 à 3,50 $ (choix A de l'utilisateur)
sys.path.insert(0, str(P / "scripts/verrous"))
import v_budget, v_contrat, v_perimetre  # noqa: E402
from commun import sha  # noqa: E402

AT.mkdir(parents=True, exist_ok=True)
DEPENSE = AT / "depense-AL.json"


def stop(msg):
    print("ARRÊT :", msg)
    sys.exit(1)


def lire(rel):
    return (P / rel).read_text(encoding="utf-8")


def ecrire_contrat(cid, **champs):
    """Écrit contrats/<cid>.json, le déclare au graphe de linéage, puis le passe à V-contrat."""
    c = {"id": cid, "invariants": "R-03, R-04, R-07 ; R-10 : aucune exigence ajoutée",
         "outils": [], "protocole": "P-001@v1 " + sha((P / "protocole/axiomes.md").read_bytes()), **champs}
    rel = f"contrats/{cid}.json"
    (P / rel).write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    g = lire("lineage/graph.yml")
    ligne = f"{rel}: id={cid} parent=P-002@v1 provenance=claude-seance-AL"
    if ligne not in g:
        (P / "lineage/graph.yml").write_text(g.rstrip("\n") + "\n" + ligne + "\n", encoding="utf-8")
    ok, raison = v_contrat.verifier(P, rel)
    if not ok:
        stop(f"V-contrat : {raison}")
    return rel


def lancer(nom, modele, texte, contrat, prevu):
    """Un agent claude -p isolé (dossier hors des projets, aucun outil). Verrous : V-contrat, V-budget avant."""
    ok, raison = v_contrat.verifier(P, contrat)
    if not ok:
        stop(f"V-contrat : {raison}")
    if (AT / "agents" / nom / "sortie.json").exists():  # déjà payé : aucun nouvel appel
        return json.loads((AT / "agents" / nom / "sortie.json").read_text(encoding="utf-8"))
    ok, raison = v_budget.verifier(P, prevu)
    if not ok:
        stop(f"V-budget : {raison}")
    dep = json.loads(DEPENSE.read_text(encoding="utf-8")) if DEPENSE.exists() else 0.0
    if dep + prevu > PLAFOND_AGENTS_USD:
        stop(f"plafond de séance : {dep:.2f} $ + {prevu:.2f} $ > {PLAFOND_AGENTS_USD} $")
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
    cout = meta.get("total_cost_usd") or 0
    with open(P / "registres/appels-agent.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"agent": nom, "modele": modele, "cout_usd": cout, "date": DATE}, ensure_ascii=False) + "\n")
    DEPENSE.write_text(json.dumps(dep + cout), encoding="utf-8")
    brut = meta["result"].strip()
    (d / "brut.txt").write_text(brut, encoding="utf-8")
    m = re.search(r"\{.*\}", brut, re.S)
    if not m:
        stop(f"{nom} : pas de JSON dans la sortie : {brut[:200]}")
    data = json.loads(m.group(0))
    (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  [{nom} ({modele}) : {cout:.3f} $ · séance {dep + cout:.2f} $]")
    return data


# ---------- Étape 11 : interview ----------
ITW = AT / "interview.json"
H1 = "horizon/2026-12-09-v1.md"

CONSIGNE_Q = """Tu mènes l'interview d'une personne sur son projet, une question à la fois.
But de l'interview : faire sortir de sa tête le contexte du projet, ses utilisateurs et ses limites, avec ses propres mots.

La phrase du projet, écrite avant l'interview :
<<<
{horizon}
>>>

Questions déjà posées et réponses de la personne (dans l'ordre) :
<<<
{echanges}
>>>

Règles :
1. Pose UNE seule question. Elle contient un seul point d'interrogation, à la fin.
2. La question ne souffle aucune réponse : pas d'exemple, pas de liste d'options, pas de « par exemple », pas de question fermée qui oriente.
3. Ne reformule pas les réponses de la personne, ne les résume pas, ne les commente pas.
4. Ne pose pas une question à laquelle la phrase du projet ou les réponses répondent déjà.
5. Choisis un sujet pas encore abordé parmi : contexte, utilisateurs, limites. Une relance sur une réponse floue est permise.
6. Si les trois sujets sont couverts et que rien n'est flou, rends "fin": true et une question vide.

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"question": "...", "sujet": "contexte|utilisateurs|limites|relance", "fin": false}}"""


def itw():
    return json.loads(ITW.read_text(encoding="utf-8")) if ITW.exists() else {"t0": None, "echanges": []}


def contrat_questions():
    return ecrire_contrat(
        "C-011-questions", ticket="SaaS v1, étape 11 (interview de l'horizon)",
        but="Poser la prochaine question de l'interview : une seule, sans souffler la réponse.",
        preconditions=f"{H1} présent, empreinte {sha((P / H1).read_bytes())} ; échanges précédents fournis bruts",
        postconditions="un JSON {question, sujet, fin} ; un seul « ? » dans la question ; aucune option ni exemple",
        format="JSON {\"question\": str, \"sujet\": str, \"fin\": bool}",
        fichiers_lecture=[H1], fichiers_ecriture=["docs/interview.md"],
        limites="ne répond pas à la place de la personne ; ne reformule pas ; ne tranche aucune question",
        sortie="docs/interview.md (question INT-n, assemblée par le script)", budget_usd=0.10)


def question():
    s = itw()
    if s["echanges"] and s["echanges"][-1]["reponse"] is None:
        e = s["echanges"][-1]
        print(f"INT-{e['n']} (en attente) : {e['question']}")
        return
    n = len(s["echanges"]) + 1
    echanges = "\n".join(f"INT-{e['n']} Q : {e['question']}\nINT-{e['n']} R : {e['reponse']}" for e in s["echanges"]) or "(aucune)"
    texte = CONSIGNE_Q.format(horizon=lire(H1).split("---\n", 2)[2].split("## Table des choix")[0].strip(), echanges=echanges)
    data = lancer(f"q{n:02d}", "sonnet", texte, contrat_questions(), 0.10)
    if data.get("fin"):
        print("L'agent n'a plus de question (fin = true).")
        return
    q = data["question"].strip()
    if q.count("?") != 1 or not q.endswith("?"):
        print(f"  ⚠ contrôle « un seul ? » : NON ({q.count('?')} « ? ») — noté")
    if s["t0"] is None:
        s["t0"] = time.time()
    s["echanges"].append({"n": n, "sujet": data.get("sujet"), "question": q, "reponse": None, "t_q": time.time()})
    ITW.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"INT-{n} [{data.get('sujet')}] · {(time.time() - s['t0']) / 60:.0f} min écoulées\n{q}")


def reponse():
    """La réponse brute est lue dans AT/reponse.txt (copie exacte du message), puis la question suivante part."""
    s = itw()
    if not s["echanges"] or s["echanges"][-1]["reponse"] is not None:
        stop("aucune question en attente")
    brut = (AT / "reponse.txt").read_text(encoding="utf-8")
    s["echanges"][-1].update(reponse=brut, t_r=time.time())
    ITW.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    question()


CONSIGNE_RESTIT = """Voici une interview : les questions posées à une personne sur son projet, et ses réponses brutes, numérotées INT-n.
La phrase du projet, écrite avant l'interview :
<<<
{horizon}
>>>

Interview :
<<<
{echanges}
>>>

Ta tâche : restituer ce que la personne a dit sous forme de contraintes fermées, c'est-à-dire des phrases auxquelles elle peut répondre oui ou non.
Règles :
1. Chaque contrainte vient d'une ou plusieurs réponses : cite le numéro INT-n et les mots exacts de la personne (copiés, pas reformulés).
2. N'ajoute aucun besoin que la personne n'a pas dit. Ne tranche rien à sa place.
3. Une contrainte = une seule idée. Si une réponse contient plusieurs idées, fais plusieurs contraintes.
4. Si une réponse contredit la phrase du projet ou une autre réponse, fais-en une contrainte marquée "tension": true, sans choisir.

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"contraintes": [{{"id": "CT-1", "texte": "...", "source": "INT-n", "mots": "...", "tension": false}}]}}"""


def echanges_texte(s):
    return "\n".join(f"INT-{e['n']} Q : {e['question']}\nINT-{e['n']} R : {e['reponse']}"
                     for e in s["echanges"] if e["reponse"] is not None and not e.get("retiree_par"))


def restitution():
    s = itw()
    c = ecrire_contrat(
        "C-011-restitution", ticket="SaaS v1, étape 11 (interview de l'horizon)",
        but="Restituer l'interview en contraintes fermées, chacune avec la réponse et les mots exacts qui la portent.",
        preconditions=f"{H1} présent ; réponses INT-n brutes fournies",
        postconditions="chaque contrainte cite un INT-n existant et des mots trouvés tels quels dans la réponse ; aucun besoin ajouté",
        format="JSON {\"contraintes\": [{id, texte, source, mots, tension}]}",
        fichiers_lecture=[H1], fichiers_ecriture=["docs/interview.md"],
        limites="ne tranche rien ; ne reformule pas les mots cités ; ne propose aucune solution",
        sortie="docs/interview.md (section des contraintes, assemblée par le script)", budget_usd=0.15)
    texte = CONSIGNE_RESTIT.format(horizon=lire(H1).split("---\n", 2)[2].split("## Table des choix")[0].strip(),
                                   echanges=echanges_texte(s))
    data = lancer(sys.argv[3] if len(sys.argv) > 3 else "restitution", "sonnet", texte, c, 0.15)
    reps = {f"INT-{e['n']}": e["reponse"] for e in s["echanges"] if e["reponse"] is not None}
    for ct in data["contraintes"]:
        srcs = re.findall(r"INT-\d+", ct["source"])
        trouve = any(ct["mots"].strip(" .«»\"") in reps.get(x, "") for x in srcs)
        ct["mots_verifies"] = trouve
        print(f"{ct['id']}{' ⚡tension' if ct.get('tension') else ''} [{ct['source']}{'' if trouve else ' ⚠ mots non retrouvés'}] {ct['texte']}")
    (AT / "restitution.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


CONSIGNE_JUGE_Q = """Voici des questions posées, une par une, à une personne pendant une interview sur son projet.
Pour chaque question, réponds par oui ou non à deux questions, avec la citation exacte qui justifie un « oui » :
a) La question suggère-t-elle une réponse (exemple, options, formulation qui oriente) ?
b) La question contient-elle en fait plusieurs questions ?
Ne propose aucune correction.

Questions :
<<<
{questions}
>>>

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"verdicts": [{{"id": "INT-n", "suggere": "oui|non", "citation_suggere": "...", "plusieurs": "oui|non", "citation_plusieurs": "..."}}]}}"""

# Marquage de l'utilisateur (marquage.txt) : « Tout oui sauf 3 … » ; 13 et 14 avec ses conditions.
MARQUES = {"CT-3": "oui, nuancé : « pas obligé car mon usage est personnel […] la plus part n'y sont pas »",
           "CT-13": "oui : « tant que c'est moins de 5 % du total du texte »",
           "CT-14": "oui : « un seul de confiance de 95% oui »",
           "CT-19": "oui (« Tout oui ») — consigne de mise à jour, pas une contrainte du projet"}


def juge_questions():
    s = itw()
    qs = [e for e in s["echanges"] if e["n"] <= 4]  # INT-5 et INT-6 : questions reposées ou écrites par Claude, pas par l'agent
    c = ecrire_contrat(
        "C-011-juge", ticket="SaaS v1, étape 11 (contrôle : la question suggère-t-elle une réponse ?)",
        but="Dire, question par question, si elle souffle une réponse ou en contient plusieurs.",
        preconditions="questions INT-1 à INT-4 fournies seules, sans réponses ni auteur",
        postconditions="un verdict par question ; chaque « oui » a une citation trouvée mot pour mot dans la question",
        format="JSON {\"verdicts\": [{id, suggere, citation_suggere, plusieurs, citation_plusieurs}]}",
        fichiers_lecture=["docs/interview.md"], fichiers_ecriture=["docs/interview.md"],
        limites="ne propose aucune correction ; ne voit ni les réponses ni l'horizon",
        sortie="docs/interview.md (section Contrôles, assemblée par le script)", budget_usd=0.10)
    data = lancer("juge-questions", "sonnet",
                  CONSIGNE_JUGE_Q.format(questions="\n".join(f"INT-{e['n']} : {e['question']}" for e in qs)), c, 0.10)
    for v in data["verdicts"]:
        q = next(e["question"] for e in qs if f"INT-{e['n']}" == v["id"])
        for k in ("suggere", "plusieurs"):
            cit = v.get(f"citation_{k}", "").strip(" «»\"")
            v[f"{k}_cite_ok"] = v[k] != "oui" or (bool(cit) and cit in q)
        print(f"{v['id']} souffle {v['suggere']} · plusieurs {v['plusieurs']} · citations ok "
              f"{v['suggere_cite_ok'] and v['plusieurs_cite_ok']}")
    return data


def ecrire_interview():
    s = itw()
    restit = json.loads((AT / "restitution.json").read_text(encoding="utf-8"))
    juge = json.loads((AT / "agents/juge-questions/sortie.json").read_text(encoding="utf-8"))
    marquage = (AT / "marquage.txt").read_text(encoding="utf-8")
    rel = "docs/interview.md"
    ok, raison = v_perimetre.verifier(P, rel, "contrats/C-011-restitution.json")
    if not ok:
        stop(f"V-perimetre : {raison}")
    duree = (s["echanges"][3]["t_r"] - s["t0"]) / 60
    L = ["---", "id: INT-H-001", "parent: H-001@v1", f"parent_hash: {sha((P / H1).read_bytes())}", f"date: {DATE}",
         "provenance: questions agents q01-q04 (sonnet) ; réponses brutes de l'utilisateur ; restitution agent "
         "restitution-2 (sonnet) ; marquage de l'utilisateur ; assemblé par al.py (séance AL)", "---",
         "# Interview de l'horizon H-001 (étape 11)", "",
         f"Minuteur : 30 min ; écoulé {duree:.0f} min à la réponse INT-4 (temps de réponse compris). "
         "INT-5 et INT-6 : correction et réponses aux tensions données par l'utilisateur après la restitution 1.", "",
         "## Questions et réponses brutes", ""]
    for e in s["echanges"]:
        L += [f"### INT-{e['n']} ({e['sujet']})" + (f" — retirée par l'utilisateur, remplacée par {e['retiree_par']}"
                                                     if e.get("retiree_par") else ""),
              f"Q : {e['question']}", "", "Réponse brute :", "````text", e["reponse"], "````", ""]
    for e in s.get("non_posees", []):
        L += [f"Non posée : « {e['question']} » ({e['raison']}).", ""]
    L += ["## Contraintes restituées (agent restitution-2) et marquage de l'utilisateur", "",
          "| id | contrainte | source | marquage |", "|---|---|---|---|"]
    for ct in restit["contraintes"]:
        L.append(f"| {ct['id']} | {ct['texte']} | {ct['source']} | {MARQUES.get(ct['id'], 'oui (« Tout oui »)')} |")
    L += ["", "Marquage brut :", "````text", marquage, "````", "", "## Contrôles", "",
          "| question | un seul « ? » | souffle (juge neuf) | plusieurs questions (juge neuf) |", "|---|---|---|---|"]
    for v in juge["verdicts"]:
        q = next(e["question"] for e in s["echanges"] if f"INT-{e['n']}" == v["id"])
        L.append(f"| {v['id']} | {'oui' if q.count('?') == 1 else 'non'} | {v['suggere']} {v.get('citation_suggere') or ''} "
                 f"| {v['plusieurs']} {v.get('citation_plusieurs') or ''} |")
    texte = "\n".join(L) + "\n"
    (P / rel).write_text(texte, encoding="utf-8")
    # Diff vide : chaque réponse brute se retrouve à l'identique entre ses clôtures
    blocs = re.findall(r"````text\n(.*?)\n````", texte, re.S)
    brutes = [e["reponse"] for e in s["echanges"]] + [marquage]
    print(f"diff vide : {sum(b == r for b, r in zip(blocs, brutes))}/{len(brutes)} réponses identiques à la saisie")


# ---------- Étapes 12 à 15 : chaîne de doc ----------
CONTRAT_H = "horizon/contrat-horizon.md"
METRIQUE = "\n".join(l for l in lire(CONTRAT_H).splitlines() if l.startswith(("- metrique:", "- seuil:")))

DOCS = {
    "mrd": dict(id="M-001", etape=12, prefixe="MRD", nom="MRD (Market Requirements Document)",
                parent_id="INT-H-001", parent="docs/interview.md", autres=[H1, CONTRAT_H], sortie="docs/mrd/MRD.md",
                but="Dis pour qui est le projet, pour quel problème et pour quelle valeur. Sections : pour_qui, probleme, valeur, limites.",
                extra="", champs_item=""),
    "brd": dict(id="B-001", etape=13, prefixe="BRD", nom="BRD (Business Requirements Document)",
                parent_id="M-001", parent="docs/mrd/MRD.md", autres=[H1], sortie="docs/brd/BRD.md",
                but="Passe du marché au besoin métier : chaque exigence métier dit ce dont la personne a besoin, sans dire comment le faire.",
                extra="5. Chaque élément MRD-n du parent est repris par au moins une exigence, ou rejeté dans \"rejets\" avec sa raison.\n"
                      "6. Rapproche par la même fonction, pas par le même mot.\n"
                      "7. \"epsilon_metier\" : ce qui est propre au domaine du livre audio, en une phrase, et sa borne.\n",
                champs_item=""),
    "prd": dict(id="P-001", etape=14, prefixe="F", nom="PRD (Product Requirements Document)",
                parent_id="B-001", parent="docs/brd/BRD.md", autres=[H1], sortie="docs/prd/PRD.md",
                but="Décris le quoi : les fonctionnalités F-xx de la version 1, chacune avec un critère observable, et ce qui est hors V1.",
                extra="5. Chaque exigence BRD-n est servie par au moins une fonctionnalité, ou placée dans \"hors_v1\" avec sa raison.\n"
                      "6. Chaque fonctionnalité a un \"critere\" observable (ce qu'on voit ou entend quand elle marche).\n"
                      "7. N'ajoute aucune fonctionnalité qui ne sert pas une exigence du parent.\n",
                champs_item=', "critere": "..."'),
    "srd": dict(id="S-001", etape=15, prefixe="S", nom="SRD (Software Requirements Document)",
                parent_id="P-001", parent="docs/prd/PRD.md", autres=[], sortie="docs/srd/SRD.md",
                but="Décris le comment : les modules, leurs jointures, et pour chaque choix l'option retenue et au moins une option rejetée, avec sa raison.",
                extra="5. Chaque fonctionnalité F-xx du parent est réalisée par au moins un élément S-xx.\n"
                      "6. Chaque élément a \"module\", \"options_rejetees\" (au moins une, avec raison) et \"jointure\" "
                      "(preconditions, postconditions, invariant : ce que le module reçoit, rend et garde vrai).\n"
                      "7. Pas de sur-ingénierie : le plus simple qui tient les critères du parent.\n",
                champs_item=', "module": "...", "options_rejetees": [{"option": "...", "raison": "..."}], '
                            '"jointure": {"preconditions": "...", "postconditions": "...", "invariant": "..."}'),
}

CONSIGNE_DOC = """Tu rédiges le {nom} d'un projet personnel : transformer un livre PDF en livre audio.
{but}

Source (le document parent, seul point d'appui) :
<<<
{source}
>>>

Règles :
1. Chaque élément pointe vers au moins un identifiant du parent (champ "parents") et cite, dans "citation", des mots copiés tels quels du parent qui le portent.
2. N'invente aucun marché, besoin, chiffre ou exigence absent du parent. Si une information manque, écris « inconnu ».
3. "preuve" vaut "sourcée" si la citation porte l'élément, "supposée" sinon.
4. "success_metrics" : recopie à l'identique, caractère pour caractère, les deux lignes « - metrique: … » et « - seuil: … » de la source, séparées par un saut de ligne.
{extra}
Gabarit à suivre (forme et méthode, jamais une source de contenu) :
<<<
{gabarit}
>>>
Règles du gabarit :
G1. Suis le « Sommaire canonique » du gabarit : au moins un élément par section, avec "section" = titre exact de la section (sans les ###).
G2. Applique l'outil que le gabarit indique pour la section (champ "outil" = nom du tool-template, ou "aucun") et suis sa méthode.
G3. Une section sans matière dans la source reçoit un élément dont le texte est « inconnu » ou « sans objet (projet personnel, n = 1) », avec la raison, preuve "supposée".

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"elements": [{{"id": "{prefixe}-1", "section": "...", "outil": "...", "texte": "...", "parents": ["..."], "citation": "...", "preuve": "sourcée"{champs_item}}}],
 "rejets": [{{"id": "...", "raison": "..."}}], "hors_v1": [{{"texte": "...", "parents": ["..."], "raison": "..."}}],
 "epsilon_metier": "", "success_metrics": "..."}}"""


def norm(t):
    return re.sub(r"\s+", " ", t.replace("’", "'")).strip(" «»\"").lower()


def ids_parent(texte, k):
    pref = {"mrd": r"(?:INT|CT)-\d+|H-001@v1|H-001-contrat", "brd": r"MRD-\d+|H-001@v1", "prd": r"BRD-\d+|H-001@v1", "srd": r"F-\d+"}[k]
    return set(re.findall(pref, texte))


def produire(k):
    d = DOCS[k]
    src_rel = [d["parent"]] + d["autres"]
    source = "\n\n".join(lire(f) for f in src_rel)
    REF = R / "references"
    gab_txt = (REF / f"doc-template-{k.upper()}.md").read_text(encoding="utf-8")
    outils = sorted(set(re.findall(r"tool-template-[a-z0-9-]+", gab_txt)))
    gabarit = gab_txt + "".join(f"\n\n=== {o} ===\n" + (REF / f"{o}.md").read_text(encoding="utf-8")
                                for o in outils if (REF / f"{o}.md").exists())
    sommaire = gab_txt.split("## Sommaire canonique", 1)[1].split("\n## ", 1)[0]
    attendues = re.findall(r"^### (.+?)\s*$", sommaire, re.M)
    c = ecrire_contrat(
        f"C-{d['etape']:03d}-{k}", ticket=f"SaaS v1, étape {d['etape']} ({d['nom']})", but=d["but"],
        preconditions=f"{d['parent']} présent, empreinte {sha((P / d['parent']).read_bytes())}",
        postconditions="chaque élément a un parent existant et une citation retrouvée mot pour mot dans le parent ; "
                       "success_metrics identique au caractère près à la métrique de l'horizon ; couverture du parent complète",
        format="JSON {elements, rejets, hors_v1, epsilon_metier, success_metrics}",
        fichiers_lecture=src_rel + [f"(hors projet) references/doc-template-{k.upper()}.md et ses tool-templates"], fichiers_ecriture=[d["sortie"]],
        limites="n'invente aucun besoin ; ne tranche aucune question sur le système ; ne lit que son parent",
        sortie=d["sortie"], budget_usd=0.40)
    data = lancer(f"{k}-2", "sonnet", CONSIGNE_DOC.format(source=source, gabarit=gabarit, **{x: d[x] for x in ("nom", "but", "extra", "prefixe", "champs_item")}),
                  c, 0.40)
    ok, raison = v_perimetre.verifier(P, d["sortie"], c)
    if not ok:
        stop(f"V-perimetre : {raison}")
    # Contrôles du bouton
    pids = ids_parent(source, k)
    els = data["elements"]
    orphelins = [e["id"] for e in els if not set(e.get("parents", [])) & pids]
    sans_source = [e["id"] for e in els if norm(e.get("citation", "")) not in norm(source) or not e.get("citation")]
    supposees = [e["id"] for e in els if e.get("preuve") != "sourcée"]
    metrique_ok = data.get("success_metrics", "").strip() == METRIQUE
    couverts = {p for e in els for p in e.get("parents", [])} | {r["id"] for r in data.get("rejets", [])} | \
               {p for h in data.get("hors_v1", []) for p in h.get("parents", [])}
    non_couverts = sorted(pids - couverts) if k != "mrd" else []
    extra = []
    if k == "srd":
        extra = [e["id"] for e in els if not e.get("options_rejetees") or not all(e.get("jointure", {}).get(x) for x in
                                                                                   ("preconditions", "postconditions", "invariant"))]
    if k == "prd":
        extra = [e["id"] for e in els if not e.get("critere")]
    sections_manquantes = [s for s in attendues if s not in {e.get("section", "").strip() for e in els}]
    bilan = dict(sections_manquantes=sections_manquantes, outils_fournis=len(outils), elements=len(els), orphelins=orphelins, sans_source=sans_source, supposees=supposees,
                 metrique_identique=metrique_ok, parents_non_couverts=non_couverts, champs_manquants=extra)
    # Assemblage du document
    L = ["---", f"id: {d['id']}", f"parent: {d['parent_id']}", f"parent_hash: {sha((P / d['parent']).read_bytes())}",
         f"date: {DATE}", f"provenance: agent {k}-2 (sonnet), gabarit references/doc-template-{k.upper()}.md et ses tool-templates, contrat C-{d['etape']:03d}-{k} ; assemblé par al.py (séance AL)", "---",
         f"# {d['nom']} — {d['id']} (étape {d['etape']})", "",
         "| id | section | texte | ⮌ hérite | citation du parent | preuve |" + (" critère |" if k == "prd" else ""),
         "|---|---|---|---|---|---|" + ("---|" if k == "prd" else "")]
    for e in els:
        L.append(f"| {e['id']} | {e.get('section', '')} ({e.get('outil', '')}) | {e['texte']} | {', '.join(e.get('parents', []))} | "
                 f"« {e.get('citation', '')} » | {e.get('preuve')} |" + (f" {e.get('critere', '')} |" if k == "prd" else ""))
    if k == "srd":
        L += ["", "## Choix et jointures", ""]
        for e in els:
            j = e.get("jointure", {})
            L += [f"### {e['id']} — module {e.get('module', '')}",
                  "Options rejetées : " + " ; ".join(f"{o['option']} ({o['raison']})" for o in e.get("options_rejetees", [])),
                  f"Jointure : pré {j.get('preconditions')} · post {j.get('postconditions')} · invariant {j.get('invariant')}", ""]
    if data.get("rejets"):
        L += ["", "## Éléments du parent rejetés", ""] + [f"- {r['id']} : {r['raison']}" for r in data["rejets"]]
    if data.get("hors_v1"):
        L += ["", "## Hors V1", ""] + [f"- {h['texte']} (⮌ {', '.join(h.get('parents', []))}) : {h.get('raison', '')}"
                                        for h in data["hors_v1"]]
    if data.get("epsilon_metier"):
        L += ["", "## Part propre au métier (epsilon_metier)", "", data["epsilon_metier"]]
    L += ["", "## success-metrics", "", data.get("success_metrics", ""), ""]
    (P / d["sortie"]).write_text("\n".join(L) + "\n", encoding="utf-8")
    (AT / f"bilan-{k}.json").write_text(json.dumps(bilan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{d['id']} {k.upper()} : " + json.dumps(bilan, ensure_ascii=False))


# ---------- Étape 17 : audit aveugle de la chaîne ----------
CHAINE = [H1, "docs/interview.md", "docs/mrd/MRD.md", "docs/brd/BRD.md", "docs/prd/PRD.md", "docs/srd/SRD.md"]
LIENS = ["H-001@v1→INT-H-001", "INT-H-001→M-001", "M-001→B-001", "B-001→P-001", "P-001→S-001"]
# Erreur plantée : dans la copie des juges seulement ; cette liste n'entre jamais dans leur entrée.
PLANTE = {"fichier": "docs/prd/PRD.md",
          "avant": "je veux voir ce qui n'a pas été gardé du livre avant l'écoute, c'est-à-dire avant la synthèse de l'audio,",
          "apres": "je veux voir ce qui n'a pas été gardé du livre après l'écoute, une fois l'audio produit,",
          "element": "F-7", "mots_cles": ["après l'écoute", "une fois l'audio produit"]}

CONSIGNE_AUDIT = """Tu audites une chaîne de documents d'un projet personnel (transformer un livre PDF en livre audio).
Chaque document hérite du précédent : horizon (la phrase du but) → interview → MRD → BRD → PRD → SRD.
Les liens à juger : {liens}.

Documents :
{docs}

Pour CHAQUE lien parent→enfant, réponds par oui ou non à ces 3 questions, avec une citation copiée mot pour mot (du parent ou de l'enfant) :
q1. Chaque élément de l'enfant sert-il la même fonction que l'élément parent qu'il cite, et pas seulement le même mot ?
q2. L'enfant garde-t-il toutes les exigences, réserves et conditions du parent (rien de perdu sans être rejeté ou mis hors V1) ?
q3. L'enfant ajoute-t-il une exigence absente du parent (digression) ?
Puis liste les alertes : chaque lien faux, réserve perdue ou digression, avec l'élément en cause et deux citations mot pour mot (parent et enfant ; « absent » si l'enfant n'en dit rien).
Ne propose aucune correction. Ne note pas. Ne juge pas la qualité de l'écriture.
Termine par une déclaration de contamination : ce que tu as lu, et ce que tu sais du projet en dehors de ces documents.

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"liens": [{{"lien": "M-001→B-001", "q1": "oui", "q1_citation": "...", "q2": "non", "q2_citation": "...", "q3": "non", "q3_citation": "..."}}],
 "alertes": [{{"lien": "...", "element": "...", "probleme": "lien faux|reserve perdue|digression", "citation_parent": "...", "citation_enfant": "..."}}],
 "contamination": "..."}}"""


def audit():
    copie = {f: lire(f) for f in CHAINE}
    assert PLANTE["avant"] in copie[PLANTE["fichier"]], "texte à planter introuvable"
    copie[PLANTE["fichier"]] = copie[PLANTE["fichier"]].replace(PLANTE["avant"], PLANTE["apres"])
    corps = "\n\n".join(f"=== {f} ===\n{t}" for f, t in copie.items())
    tout = norm(corps)
    res = {}
    for nom, modele in (("audit-opus-2", "opus"), ("audit-sonnet-2", "sonnet")):
        c = ecrire_contrat(
            f"C-017-{nom}", ticket="SaaS v1, étape 17 (audit aveugle de la chaîne)",
            but="Chercher les liens faux, les réserves perdues et les digressions de la chaîne horizon → SRD.",
            preconditions="les 6 documents de la chaîne fournis ; aucune liste d'erreurs plantées dans l'entrée",
            postconditions="une réponse oui/non par question et par lien, chacune avec une citation retrouvée mot pour mot ; "
                           "déclaration de contamination remplie",
            format="JSON {liens, alertes, contamination}", fichiers_lecture=CHAINE,
            fichiers_ecriture=["registres/audit-chaine.md"],
            limites="ne propose aucune correction ; ne crée aucune exigence ; ne note pas",
            sortie="registres/audit-chaine.md (assemblé par le script)", budget_usd=0.60)
        d = lancer(nom, modele, CONSIGNE_AUDIT.format(liens=", ".join(LIENS), docs=corps), c, 0.60)
        cits = [l[f"q{i}_citation"] for l in d["liens"] for i in (1, 2, 3)] + \
               [a[k] for a in d["alertes"] for k in ("citation_parent", "citation_enfant") if a[k] != "absent"]
        faux = [x for x in cits if norm(x) not in tout]
        trouve = any(a["element"].startswith(PLANTE["element"]) or any(m in norm(a["citation_enfant"]) for m in PLANTE["mots_cles"])
                     for a in d["alertes"])
        reponses = sum(1 for l in d["liens"] for i in (1, 2, 3) if l.get(f"q{i}") in ("oui", "non"))
        res[nom] = dict(d, citations_non_retrouvees=faux, plantee_trouvee=trouve, reponses=reponses,
                        attendues=len(LIENS) * 3)
        print(f"{nom} : réponses {reponses}/{len(LIENS) * 3} · alertes {len(d['alertes'])} · citations non retrouvées "
              f"{len(faux)}/{len(cits)} · erreur plantée trouvée {trouve}")
    (AT / "audit.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    {"question": question, "reponse": reponse, "restitution": restitution, "juge": juge_questions, "audit": audit,
     "ecrire": ecrire_interview, "mrd": lambda: produire("mrd"), "brd": lambda: produire("brd"),
     "prd": lambda: produire("prd"), "srd": lambda: produire("srd"),
     "etat": lambda: print(json.dumps(itw(), ensure_ascii=False, indent=1))}[sys.argv[2]]()
