# Séance AP : 2 juges claude -p isolés (opus, sonnet) sur les étapes 28 (capacité, budget) et 29 (Sprint Goal, sélection).
"""Usage : python -X utf8 juges_ap.py [tour] — sorties dans ./juges/<tour>-<nom>/ ; brut écrit avant le parsing."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
TOUR = sys.argv[1] if len(sys.argv) > 1 else "t1"
lire = lambda rel: (P / rel).read_text(encoding="utf-8").replace("\r\n", "\n")
oss = (ICI.parents[0] / "AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md").read_text(encoding="utf-8").splitlines()
SEL = ["T-001", "T-002", "T-003"]
recit = lambda t: re.search(r"^# .*?(?=^## Critères|\Z)", lire(f"backlog/tickets/{t}.md"), re.S | re.M).group(0).strip()
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Un projet suit un processus Scrum en étapes. On vient de faire l'étape 28 (capacité, vélocité, budget du sprint 1) et l'étape 29 (Sprint Planning : Sprint Goal et sélection). Les décisions humaines (PO, équipe) ont été prises par l'IA sur mandat de l'utilisateur ; c'est permis et noté ailleurs.
Tu ne crées pas d'exigence : seuls le texte des étapes, le Product Goal et les fichiers donnés font foi. Un défaut sans citation copiée mot pour mot de ce texte ne compte pas.

Questions :
A. capacite : capacite.json suit-il l'étape 28 (capacité déclarée, au sprint 1 une charge d'essai de 3 petits tickets au plus, vélocité inconnue dite hypothèse, budget et coût projeté) ? Les chiffres sont-ils justes et cohérents avec capacite.md, les tailles et le budget ?
B. sprint_goal : SG-01 dit-il pourquoi le sprint a de la valeur (pas une liste de tickets), est-il relié à PG-001, et reste-t-il vrai si un ticket change ?
C. selection : uniquement des tickets ready, somme ≤ capacité, chaque ticket en rapport avec le Goal, dates et budget fixés ?
D. exigences_ajoutees : la sortie exige-t-elle quelque chose que ni les étapes ni PG-001 ne portent ?
E. decisions_utilisateur : la sortie tranche-t-elle une question que seul l'utilisateur peut trancher (et pas seulement un rôle Scrum) ?

== TEXTE DES ÉTAPES 28 ET 29 ==
{chr(10).join(oss[367:392])}

== PRODUCT GOAL (backlog/product-goal.md) ==
{lire("backlog/product-goal.md")}

== scrum/capacite.md ==
{lire("scrum/capacite.md")}

== sprints/S-01/capacite.json ==
{lire("sprints/S-01/capacite.json")}

== TAILLES (backlog/estimations.md) ==
{lire("backlog/estimations.md")}

== PORTE READY (backlog/ready.md) ==
{lire("backlog/ready.md")}

== RÉCITS DES TICKETS SÉLECTIONNÉS ==
{(chr(10) * 2).join(recit(t) for t in SEL)}

== SORTIE JUGÉE : sprints/S-01/sprint-backlog.md ==
{lire("sprints/S-01/sprint-backlog.md")}

Réponds UNIQUEMENT par un JSON :
{{"capacite": {{"conforme": "oui|non", "defauts": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}]}},
 "sprint_goal": {{"conforme": "oui|non", "defauts": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}]}},
 "selection": {{"conforme": "oui|non", "defauts": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}]}},
 "exigences_ajoutees": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}],
 "decisions_utilisateur": [{{"texte": "<une phrase>", "citation": "<extrait exact>"}}]}}
Listes vides si rien. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
cit = lambda x: "" if norm(x.get("citation", "")) in REF else " (citation introuvable)"
total = 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = ICI / "juges" / f"{TOUR}-{nom}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        if subprocess.run([sys.executable, "-X", "utf8", str(P / "scripts/verrous/v_contrat.py"), f"contrats/C-029-{nom}.json"], cwd=P).returncode:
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
            f.write((json.dumps({"agent": f"{nom}-ap-{TOUR}", "modele": modele, "cout_usd": meta.get("total_cost_usd"),
                                 "date": "2026-12-10"}, ensure_ascii=False) + "\r\n").encode("utf-8"))
    x = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]; total += cout
    print(f"\n## {nom} ({cout:.2f} $)")
    for q in ["capacite", "sprint_goal", "selection"]:
        print(f"{q} : {x[q]['conforme']}" + "".join(f"\n   - {y['texte']} « {y['citation'][:100]} »{cit(y)}" for y in x[q]["defauts"]))
    for q in ["exigences_ajoutees", "decisions_utilisateur"]:
        for y in x[q]: print(f"{q} : {y['texte']} « {y['citation'][:100]} »{cit(y)}")
print(f"\nCoût total : {total:.2f} $")
