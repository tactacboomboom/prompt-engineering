# Séance AO : 2 juges claude -p isolés (opus, sonnet) sur l'affinage (étape 26) et l'ordre (étape 25).
"""Usage : python -X utf8 juges_ao.py [tour] — sorties dans ./juges/<tour>-<nom>/ ; brut écrit avant le parsing."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
TOUR = sys.argv[1] if len(sys.argv) > 1 else "t1"
nl = lambda s: s.replace("\r\n", "\n")
corps = lambda t: re.sub(r"^---\n.*?\n---\n", "", nl(t), count=1, flags=re.S).strip()
avant = corps(subprocess.run(["git", "show", "0da0d86:backlog/tickets/T-004.md"], cwd=P, capture_output=True, text=True, encoding="utf-8").stdout)
srd = {m.group(1): m.group(0) for m in re.finditer(r"^\| (S-\d+) \|.*$", nl((P / "docs/srd/SRD.md").read_text(encoding="utf-8")), re.M)}
tickets = sorted((P / "backlog/tickets").glob("T-*.md"))
lies = sorted({s.strip() for f in tickets for s in re.search(r"^srd: (.*)$", f.read_text(encoding="utf-8"), re.M).group(1).split(",")}, key=lambda s: int(s[2:]))
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Des tickets de backlog (Scrum) viennent d'être affinés : des Developers ont posé des questions, le PO a répondu, un ticket trop gros (T-004) a été découpé en T-004, T-013 et T-014, et des critères ont été précisés. Les tickets réalisent des éléments S-xx d'un document technique (SRD), donné ci-dessous réduit aux lignes liées.
Tu ne crées pas d'exigence : seuls le SRD et les réponses du PO font foi. Un défaut sans citation copiée mot pour mot de ce texte ne compte pas.

Questions :
A. couverture_t004 : chaque critère de T-004 AVANT affinage est-il couvert par l'union de T-004, T-013, T-014 et T-005 après affinage ? Liste chaque élément perdu.
B. perimetre : un ticket affiné demande-t-il quelque chose que ni son SRD ni une réponse du PO ne porte (périmètre agrandi pendant la discussion) ? Ou a-t-il perdu une exigence de son SRD ?
C. reponses_srd : chaque réponse du PO marquée « SRD » est-elle vraiment écrite dans les lignes du SRD données ? (oui/non pour chacune)
D. criteres_sans_parent : critères ajoutés ou modifiés à l'affinage qui n'ont de parent ni dans le SRD ni dans une réponse du PO.
E. ordre : l'ordre du backlog respecte-t-il les dépendances écrites dans les tickets ? Un ticket aurait-il dû être placé plus haut pour réduire un risque, si les dépendances le permettaient ?

== T-004 AVANT AFFINAGE ==
{avant}

== RÉPONSES DU PO ==
{(ICI / "reponses-t2.md").read_text(encoding="utf-8")}

== LIGNES DU SRD ==
{chr(10).join(srd[s] for s in lies if s in srd)}

== ORDRE DU BACKLOG ==
{corps((P / "backlog/ordre.md").read_text(encoding="utf-8"))}

== TICKETS APRÈS AFFINAGE (entiers) ==
{(chr(10) * 2).join(corps(f.read_text(encoding="utf-8")) for f in tickets)}

Réponds UNIQUEMENT par un JSON :
{{"couverture_t004": {{"complete": "oui|non", "perdus": [{{"citation": "<extrait exact de T-004 avant>"}}]}},
 "perimetre": [{{"ticket": "T-xxx", "type": "agrandi|perdu", "texte": "<une phrase>", "citation": "<extrait exact>"}}],
 "reponses_srd": [{{"reponse": "<début de la réponse>", "dans_srd": "oui|non", "citation": "<extrait exact du SRD ou vide>"}}],
 "criteres_sans_parent": [{{"ticket": "T-xxx", "citation": "<extrait exact>", "raison": "<une phrase>"}}],
 "ordre": {{"dependances_respectees": "oui|non", "remarques": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}]}}}}
Listes vides si rien. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
cit = lambda x: "" if norm(x.get("citation", "")) in REF else " (citation introuvable)"
total = 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = ICI / "juges" / f"{TOUR}-{nom}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        if subprocess.run([sys.executable, "-X", "utf8", str(P / "scripts/verrous/v_contrat.py"), f"contrats/C-026-{nom}.json"], cwd=P).returncode:
            sys.exit(f"ARRÊT : contrat {nom} refusé")
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", "0.50", "--output-format", "json"],
                           input=ENTREE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        (d / "brut-meta.txt").write_text(p.stdout, encoding="utf-8")
        if p.returncode != 0:
            sys.exit(f"ARRÊT {nom} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
        m = re.search(r"\{.*\}", meta["result"], re.S)
        (d / "sortie.json").write_text(json.dumps(json.loads(m.group(0)), ensure_ascii=False, indent=1), encoding="utf-8")
        with open(P / "registres/appels-agent.jsonl", "ab") as f:
            f.write((json.dumps({"agent": f"{nom}-ao-{TOUR}", "modele": modele, "cout_usd": meta.get("total_cost_usd"),
                                 "date": "2026-12-10"}, ensure_ascii=False) + "\r\n").encode("utf-8"))
    x = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]; total += cout
    print(f"\n## {nom} ({cout:.2f} $)")
    print(f"A. couverture T-004 : {x['couverture_t004']['complete']}" + "".join(f"\n   perdu : « {y['citation'][:110]} »{cit(y)}" for y in x["couverture_t004"]["perdus"]))
    for y in x["perimetre"]: print(f"B. {y['ticket']} {y['type']} : {y['texte']} « {y['citation'][:90]} »{cit(y)}")
    for y in x["reponses_srd"]:
        if y["dans_srd"] != "oui": print(f"C. réponse pas dans le SRD : {y['reponse'][:90]}")
    for y in x["criteres_sans_parent"]: print(f"D. {y['ticket']} : {y['raison']} « {y['citation'][:90]} »{cit(y)}")
    print(f"E. dépendances respectées : {x['ordre']['dependances_respectees']}" + "".join(f"\n   {y['texte']}{cit(y)}" for y in x["ordre"]["remarques"]))
print(f"\nCoût : {total:.2f} $ · entrée : {len(ENTREE)} caractères")
