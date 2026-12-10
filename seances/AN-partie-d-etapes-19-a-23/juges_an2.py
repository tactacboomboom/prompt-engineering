# Séance AN, tour 2 : 2 juges claude -p sur les seules lignes changées depuis le tour 1 (+ T-011, T-012 nouveaux).
import json, re, subprocess, sys, difflib
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = ICI.parents[1] / "projet-livre-audio"
avant = (ICI / "juges/t1-juge-opus/entree.txt").read_text(encoding="utf-8")
corps = lambda f: re.sub(r"^---\n.*?\n---\n", "", f.read_text(encoding="utf-8"), count=1, flags=re.S).strip()
def entete_utile(f):
    return "\n".join(l for l in f.read_text(encoding="utf-8").split("---")[1].splitlines() if l.split(":")[0] in ("id", "parent", "srd", "prd"))
A = avant.split("== EPICS ==")[1].split("Réponds UNIQUEMENT")[0].splitlines()
N = "\n".join(entete_utile(f) + "\n" + corps(f) for f in sorted((P / "backlog/epics").glob("E-*.md")))
N += "\n" + "\n\n".join(entete_utile(f) + "\n" + corps(f) for f in sorted((P / "backlog/tickets").glob("T-*.md")))
N = N.splitlines()
diff = [l for l in difflib.unified_diff(A, N, lineterm="", n=0) if not l.startswith(("---", "+++", "@@"))]
srd = {m.group(1): m.group(0) for m in re.finditer(r"^\| (S-\d+) \|.*$", (P / "docs/srd/SRD.md").read_text(encoding="utf-8"), re.M)}
prd = {m.group(1): m.group(0) for m in re.finditer(r"^\| ([EFW]-\d+) \|.*$", (P / "docs/prd/PRD.md").read_text(encoding="utf-8"), re.M)}
DEFAUTS = """1. E-03 contenait « 1 semaine », borne absente du Product Goal.
2. T-001 mêlait plusieurs buts et sortait de son epic (agrégats de stockage, hors ligne).
3. T-008 sortait de son epic (voix française = F-2, epic E-01) et ajoutait « avec sa cause », absent de S-9.
4. Exigences SRD perdues : « Chaque erreur écrit un message en français nommant la cause » (T-002, T-003, T-007, T-008) ; PyMuPDF (T-002) ; « synthèse vocale locale hors ligne » (T-008) ; ffmpeg et fichier de métadonnées (T-009) ; listes de S-5 et « kept.json (texte gardé par chapitre) » (T-004) ; motifs et règles de remplacement de S-6 (T-005) ; Livre et Règles (version) de S-15 (T-001).
5. Manques : aucun ticket ne vérifie qu'après une relance le passage corrigé est lu ; aucun ticket n'enregistre l'arrêt daté et motivé ; aucun parcours de bout en bout sur un vrai livre."""
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Un Product Goal est découpé en epics, puis en tickets qui réalisent des lignes d'un document technique (SRD) et d'un document produit (PRD). Au tour précédent, deux juges ont relevé les défauts ci-dessous ; Claude a corrigé les lignes concernées (lignes « - » = avant, « + » = après ; T-011 et T-012 sont nouveaux).
Ta tâche : pour chaque défaut, dire s'il est réglé ; puis dire si les corrections CRÉENT un nouveau défaut (critère qui ne se tranche pas par oui ou non, ticket à deux buts, ticket hors de son epic, exigence sans parent, contradiction). Ne relève pas les défauts qui existaient avant ces corrections. Tu ne crées pas d'exigence. Une citation doit être copiée mot pour mot de ce texte.

== DÉFAUTS DU TOUR PRÉCÉDENT ==
{DEFAUTS}

== PRODUCT GOAL ==
{corps(P / "backlog/product-goal.md")}

== LIGNES PARENTES (PRD, SRD) ==
{chr(10).join(prd.values())}
{chr(10).join(v for k, v in srd.items() if k not in ("S-1", "S-20", "S-22"))}

== LIGNES CHANGÉES ==
{chr(10).join(diff)}

Réponds UNIQUEMENT par un JSON :
{{"defauts": [{{"n": 1, "verdict": "réglé|partiel|non réglé", "citation": "<extrait exact>", "raison": "<une phrase>"}}],
 "nouveaux": [{{"defaut": "<défaut créé par ces corrections>", "citation": "<extrait exact>"}}]}}
"nouveaux": [] si rien. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE); total = 0; nouveaux = 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = ICI / "juges" / f"t2-{nom}"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", "1.00", "--output-format", "json"],
                           input=ENTREE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        (d / "brut-meta.txt").write_text(p.stdout, encoding="utf-8")
        if p.returncode != 0: sys.exit(f"ARRÊT {nom} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
        (d / "sortie.json").write_text(json.dumps(json.loads(re.search(r"\{.*\}", meta["result"], re.S).group(0)), ensure_ascii=False, indent=1), encoding="utf-8")
    data = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]; total += cout; nouveaux += len(data["nouveaux"])
    cit = lambda x: "" if norm(x.get("citation", "")) in REF else " (citation introuvable)"
    print(f"\n## {nom} ({cout:.2f} $)")
    for x in data["defauts"]: print(f"- défaut {x['n']} : [{x['verdict']}] {x['raison']}{cit(x)}")
    for x in data["nouveaux"]: print(f"- NOUVEAU : {x['defaut']} « {x['citation'][:100]} »{cit(x)}")
print(f"\nCoût : {total:.2f} $ · entrée : {len(ENTREE)} caractères · lignes changées : {len(diff)} · nouveaux : {nouveaux}")
