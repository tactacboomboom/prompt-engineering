# Séance AO : 3 estimateurs claude -p isolés (opus, sonnet, haiku) sur les 12 tickets (étape 26, réunion simulée).
"""Usage : python -X utf8 estimer.py [tour] [T-xxx ...] — sorties dans ./estimations/<tour>-<modele>/ ; brut écrit avant le parsing.
Un tour suivant peut porter sur une partie des tickets, avec les réponses du PO (reponses-<tour>.md) jointes."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
TOUR = sys.argv[1] if len(sys.argv) > 1 else "t1"
CIBLES = sys.argv[2:]
PLAFOND = 0.50
corps = lambda f: re.sub(r"^---\n.*?\n---\n", "", f.read_text(encoding="utf-8").replace("\r\n", "\n"), count=1, flags=re.S).strip()
srd = {m.group(1): m.group(0) for m in re.finditer(r"^\| (S-\d+) \|.*$", (P / "docs/srd/SRD.md").read_text(encoding="utf-8").replace("\r\n", "\n"), re.M)}
tickets = [f for f in sorted((P / "backlog/tickets").glob("T-*.md")) if not CIBLES or f.stem in CIBLES]
liens = sorted({s.strip() for f in tickets for s in re.search(r"^srd: (.*)$", f.read_text(encoding="utf-8"), re.M).group(1).split(",")},
               key=lambda s: int(s[2:]))
rep = ICI / f"reponses-{TOUR}.md"
REPONSES = f"\n== RÉPONSES DU PO AUX QUESTIONS DU TOUR PRÉCÉDENT ==\n{rep.read_text(encoding='utf-8')}\n" if rep.exists() else ""
ENTREE = f"""Tu joues un Developer à une réunion d'affinage du backlog (Scrum). Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Le produit : un outil en ligne de commande, en Python, sur la machine d'une seule personne (le PO, qui est aussi l'utilisateur), qui transforme un livre PDF libre de droits en livre audio M4B. Aucun code n'existe encore. Un seul développeur (un agent de code) fera chaque ticket.
Tu ne modifies aucun ticket, tu n'ajoutes aucune exigence et tu ne changes pas le périmètre : tu poses des questions, tu nommes des risques, tu estimes.

Échelle de taille (travail d'un agent de code, tests compris) :
1 = une heure ou moins · 2 = une demi-journée · 3 = une journée · 5 = plus d'une journée (le ticket doit être découpé).

Pour chaque ticket :
1. questions : ce que tu dois savoir du PO avant de commencer. « bloquante » = oui si tu ne peux pas commencer sans la réponse.
2. risques : ce qui peut faire déraper la taille ; chacun avec une citation copiée mot pour mot du ticket ou du SRD.
3. taille : 1, 2, 3 ou 5.
4. decoupage : si taille 5, propose 2 ou 3 sous-tickets dont l'union couvre tous les critères ; sinon liste vide.

== LIGNES DU SRD LIÉES AUX TICKETS ==
{chr(10).join(srd[s] for s in liens if s in srd)}
{REPONSES}
== TICKETS ==
{(chr(10) * 2).join(corps(f) for f in tickets)}

Réponds UNIQUEMENT par un JSON :
{{"tickets": [{{"id": "T-001", "taille": 1, "questions": [{{"texte": "<question>", "bloquante": "oui|non"}}],
  "risques": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}], "decoupage": [{{"titre": "<sous-ticket>", "criteres": "<critères repris>"}}]}}]}}
Un objet par ticket, {len(tickets)} au total. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
total, tailles = 0, {}
for modele in ("opus", "sonnet", "haiku"):
    d = ICI / "estimations" / f"{TOUR}-{modele}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        ok = subprocess.run([sys.executable, "-X", "utf8", str(P / "scripts/verrous/v_contrat.py"), f"contrats/C-026-estim-{modele}.json"], cwd=P)
        if ok.returncode:
            sys.exit(f"ARRÊT : contrat {modele} refusé")
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", f"{PLAFOND:.2f}", "--output-format", "json"],
                           input=ENTREE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        (d / "brut-meta.txt").write_text(p.stdout, encoding="utf-8")
        if p.returncode != 0:
            sys.exit(f"ARRÊT {modele} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
        m = re.search(r"\{.*\}", meta["result"], re.S)
        (d / "sortie.json").write_text(json.dumps(json.loads(m.group(0)), ensure_ascii=False, indent=1), encoding="utf-8")
        with open(P / "registres/appels-agent.jsonl", "ab") as f:
            f.write((json.dumps({"agent": f"estim-ao-{TOUR}-{modele}", "modele": modele, "cout_usd": meta.get("total_cost_usd"),
                                 "date": "2026-12-10"}, ensure_ascii=False) + "\r\n").encode("utf-8"))
    data = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    total += json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]
    for t in data["tickets"]:
        tailles.setdefault(t["id"], {})[modele] = t
print(f"| ticket | opus | sonnet | haiku | écart | questions bloquantes |\n|---|---|---|---|---|---|")
for k in sorted(tailles):
    v = tailles[k]
    ts = [v.get(m, {}).get("taille") for m in ("opus", "sonnet", "haiku")]
    num = [x for x in ts if isinstance(x, int)]
    ech = [1, 2, 3, 5]
    ecart = max(ech.index(x) for x in num) - min(ech.index(x) for x in num) if num else "?"
    bloq = sum(1 for m in v.values() for q in m.get("questions", []) if q.get("bloquante") == "oui")
    print(f"| {k} | {' | '.join(str(x) for x in ts)} | {ecart} | {bloq} |")
faux = [(m, r["citation"][:60]) for k, v in tailles.items() for m, t in v.items() for r in t.get("risques", []) if norm(r.get("citation", "")) not in REF]
print(f"\nCitations de risque introuvables : {len(faux)}")
print(f"Coût : {total:.2f} $ · entrée : {len(ENTREE)} caractères")
