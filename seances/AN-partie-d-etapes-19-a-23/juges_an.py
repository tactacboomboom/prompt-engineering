# Séance AN : 2 juges claude -p isolés (opus, sonnet) sur PG-001, les epics et les tickets (étapes 20 et 23).
"""Usage : python -X utf8 juges_an.py [tour] — sorties dans ./juges/<tour>-<nom>/ ; brut écrit avant le parsing."""
import json, re, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
TOUR = sys.argv[1] if len(sys.argv) > 1 else "t1"
corps = lambda f: re.sub(r"^---\n.*?\n---\n", "", f.read_text(encoding="utf-8"), count=1, flags=re.S).strip()
def entete_utile(f):
    t = f.read_text(encoding="utf-8")
    return "\n".join(l for l in t.split("---")[1].splitlines() if l.split(":")[0] in ("id", "parent", "parent_prd", "srd", "prd"))
lignes = lambda rel: {m.group(1): m.group(0) for m in re.finditer(r"^\| ([A-Z]+-\d+) \|.*$", (P / rel).read_text(encoding="utf-8"), re.M)}
prd, srd = lignes("docs/prd/PRD.md"), lignes("docs/srd/SRD.md")
epics = sorted((P / "backlog/epics").glob("E-*.md")); tickets = sorted((P / "backlog/tickets").glob("T-*.md"))
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Un Product Goal (PG-001) est découpé en epics (E-xx), puis chaque epic en tickets (T-xxx). Les epics reprennent des fonctionnalités F-xx d'un document produit (PRD) ; les tickets réalisent des éléments S-xx d'un document technique (SRD). Les deux documents sont donnés, réduits aux lignes citées.
Tu ne crées pas d'exigence : seuls le PRD, le SRD et le Product Goal font foi. Un défaut sans citation copiée mot pour mot de ce texte ne compte pas.

Questions :
A. Pour chaque epic : sert-elle le Product Goal (oui ou non) ? Contient-elle quelque chose que le Product Goal ne demande pas ?
B. Pour chaque ticket :
 1. testable : chaque critère se tranche-t-il par oui ou non en regardant le livrable ? (liste les critères qui ne le peuvent pas)
 2. un seul but : le ticket vise-t-il un seul but ?
 3. dans l'epic : le ticket ne contient-il rien hors de son epic parente ?
 4. exigences perdues : quelles exigences des S-xx liés manquent au ticket ?
 5. ajouts sans parent : quelles exigences du ticket n'ont de parent ni dans ses S-xx, ni dans ses F-xx, ni dans le Product Goal ?
C. Manques : qu'est-ce qui manque à l'ensemble pour couvrir le Product Goal ?

== PRODUCT GOAL ==
{corps(P / "backlog/product-goal.md")}

== DEFINITION OF READY ==
{corps(P / "backlog/DoR.md")}

== LIGNES DU PRD ==
{chr(10).join(v for k, v in prd.items() if k[0] in "EFW")}

== LIGNES DU SRD ==
{chr(10).join(v for k, v in srd.items() if k not in ("S-1", "S-20", "S-22"))}

== EPICS ==
{chr(10).join(entete_utile(f) + chr(10) + corps(f) for f in epics)}

== TICKETS ==
{(chr(10) * 2).join(entete_utile(f) + chr(10) + corps(f) for f in tickets)}

Réponds UNIQUEMENT par un JSON :
{{"epics": [{{"id": "E-01", "sert_pg": "oui|non", "hors_pg": [{{"texte": "<défaut>", "citation": "<extrait exact>"}}]}}],
 "tickets": [{{"id": "T-001", "testable": "oui|non", "criteres_non_tranchables": [{{"citation": "<extrait exact>", "raison": "<une phrase>"}}],
   "un_seul_but": "oui|non", "dans_epic": "oui|non", "exigences_perdues": [{{"s": "S-x", "citation": "<extrait exact du SRD>"}}],
   "ajouts_sans_parent": [{{"citation": "<extrait exact du ticket>", "raison": "<une phrase>"}}]}}],
 "manques": [{{"texte": "<manque>", "citation": "<extrait exact>"}}]}}
Listes vides si rien. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
total = 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = ICI / "juges" / f"{TOUR}-{nom}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", "1.00", "--output-format", "json"],
                           input=ENTREE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        (d / "brut-meta.txt").write_text(p.stdout, encoding="utf-8")
        if p.returncode != 0:
            sys.exit(f"ARRÊT {nom} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
        m = re.search(r"\{.*\}", meta["result"], re.S)
        (d / "sortie.json").write_text(json.dumps(json.loads(m.group(0)), ensure_ascii=False, indent=1), encoding="utf-8")
    data = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]; total += cout
    print(f"\n## {nom} ({cout:.2f} $)")
    cit = lambda x: "" if norm(x.get("citation", "")) in REF else " (citation introuvable)"
    for e in data["epics"]:
        print(f"- {e['id']} sert PG : {e['sert_pg']}" + "".join(f"\n   hors PG : {x['texte']}{cit(x)}" for x in e["hors_pg"]))
    for t in data["tickets"]:
        flags = [k for k in ("testable", "un_seul_but", "dans_epic") if t[k] != "oui"]
        print(f"- {t['id']} " + ("✓" if not flags else "✗ " + ",".join(flags)))
        for x in t["criteres_non_tranchables"]: print(f"   critère : {x['raison']} « {x['citation'][:80]} »{cit(x)}")
        for x in t["exigences_perdues"]: print(f"   perdu {x['s']} : « {x['citation'][:110]} »{cit(x)}")
        for x in t["ajouts_sans_parent"]: print(f"   ajout : {x['raison']} « {x['citation'][:80]} »{cit(x)}")
    for x in data["manques"]: print(f"- MANQUE : {x['texte']}{cit(x)}")
print(f"\nCoût : {total:.2f} $ · entrée : {len(ENTREE)} caractères")
