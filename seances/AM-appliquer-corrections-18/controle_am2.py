# Séance AM, tour 2 : 2 juges claude -p isolés sur les seules lignes changées (S-4, S-9, S-18, jointure S-9).
"""Usage : python -X utf8 controle_am2.py <SRD_avant_tour2>
Règle d'arrêt : on s'arrête si aucun des 2 juges ne voit un défaut créé par ces corrections."""
import json
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
P = ICI.parent / "AJ-tour-1-etapes-1-a-8/projet"
AVANT = Path(sys.argv[1]).resolve()
AT = Path.home() / "ateliers/AM-controle-2"


def lignes(path):
    t = path.read_text(encoding="utf-8")
    return {m.group(1): m.group(0) for m in re.finditer(r"^\| ([A-Z]+-\d+) \|.*$", t, re.M)}, t.splitlines()


ra, la = lignes(AVANT)
rn, ln = lignes(P / "docs/srd/SRD.md")
prd, _ = lignes(P / "docs/prd/PRD.md")
blocs = [f"### {i}\nAVANT : {ra[i]}\nAPRÈS : {rn[i]}" for i in sorted(ra) if ra[i] != rn[i]]
blocs += [f"### hors tableau\nAVANT : {a}\nAPRÈS : {n}" for a, n in zip(la, ln) if a != n and not a.startswith("| ")]
parents = "\n".join(prd[k] for k in ("F-3", "F-5", "F-10", "W-1") if k in prd)
DEFAUTS = """1. S-9 (vu par les 2 juges) : le seuil était compté en phrases, alors que F-5 parle d'écarts constatés à l'écoute sur le texte gardé.
2. S-4 (juge A) : la ligne restait marquée « sourcée » alors qu'elle déclare un moyen supposé.
3. S-4 (juge B) : « un écart entre les deux se verra à l'écoute » n'est pas garanti, car le protocole n'écoute que le chapitre 1 et 3 extraits."""
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Un document technique (SRD) dérive d'un document produit (PRD). Au tour précédent, des juges ont relevé 3 défauts dans le SRD. Claude vient de corriger les lignes concernées.
Ta tâche : pour chaque défaut, dire s'il est réglé ; puis dire si les corrections CRÉENT un nouveau défaut (texte sans parent, contradiction avec un parent, contradiction interne, perte d'une réserve). Tu ne crées pas de nouvelles exigences. Ne relève pas les défauts qui existaient déjà avant ces corrections.

== DÉFAUTS DU TOUR PRÉCÉDENT ==
{DEFAUTS}

== LIGNES PARENTES DU PRD ==
{parents}

== LIGNES CHANGÉES DU SRD (avant / après) ==
{chr(10).join(blocs)}

Réponds UNIQUEMENT par un JSON :
{{"defauts": [{{"n": 1, "verdict": "réglé|partiel|non réglé", "citation": "<extrait exact copié du texte ci-dessus>", "raison": "<une phrase>"}}],
 "nouveaux": [{{"defaut": "<défaut créé par ces corrections>", "citation": "<extrait exact>"}}]}}
Mets "nouveaux": [] si les corrections ne créent aucun défaut. Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
total, nouveaux = 0, 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = AT / nom
    d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", "1.00", "--output-format", "json"],
                           input=ENTREE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        if p.returncode != 0:
            sys.exit(f"ARRÊT {nom} : {p.stderr[:300]} {p.stdout[:300]}")
        meta = json.loads(p.stdout)
        (d / "brut.txt").write_text(meta["result"], encoding="utf-8")
        data = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", meta["result"].strip()))
        (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
    data = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]
    total += cout
    nouveaux += len(data["nouveaux"])
    print(f"\n## {nom} ({cout:.2f} $)")
    for x in data["defauts"]:
        cit = "" if norm(x["citation"]) in REF else " (citation introuvable)"
        print(f"- défaut {x['n']} : [{x['verdict']}] {x['raison']}{cit}")
    for x in data["nouveaux"]:
        cit = "" if norm(x["citation"]) in REF else " (citation introuvable)"
        print(f"- NOUVEAU : {x['defaut']}{cit}")
print(f"\nCoût : {total:.2f} $ · entrée : {len(ENTREE)} caractères · nouveaux défauts : {nouveaux} → "
      + ("ARRÊT (règle tenue)" if nouveaux == 0 else "règle non tenue"))
