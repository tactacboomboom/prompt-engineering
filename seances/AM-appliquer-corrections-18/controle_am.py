# Séance AM : contrôle des corrections de l'étape 18.
"""Usage : python -X utf8 controle_am.py <dossier_avant_docs> [--juges]
1) squelette (script, sans modèle) ; 2) avec --juges : 2 juges claude -p isolés (opus, sonnet) sur la chair."""
import json
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
P = ICI.parent / "AJ-tour-1-etapes-1-a-8/projet"
AVANT = Path(sys.argv[1]).resolve()
AT = Path.home() / "ateliers/AM-controle"
DOCS = {"M": "mrd/MRD.md", "B": "brd/BRD.md", "P": "prd/PRD.md", "S": "srd/SRD.md"}
PARENT = {"M": "interview.md", "B": "mrd/MRD.md", "P": "brd/BRD.md", "S": "prd/PRD.md"}


def lignes(path):
    t = path.read_text(encoding="utf-8")
    rows = {m.group(1): m.group(0) for m in re.finditer(r"^\| ([A-Z]+-\d+) \|.*$", t, re.M)}
    autres = [l for l in t.splitlines() if not re.match(r"^\| [A-Z]+-\d+ \|", l)]
    return rows, autres


def parents_de(row):
    cells = [c.strip() for c in row.split("|")]
    return [x.strip() for x in cells[4].split(",") if x.strip()] if len(cells) > 4 else []


# ---------- 1. squelette ----------
ATTENDU = {"M": {"MRD-1", "MRD-7"}, "B": {"BRD-1", "BRD-2", "BRD-9", "BRD-20"},
           "P": {"F-4", "O-3"}, "S": {"S-4", "S-9", "S-18", "S-19", "S-21"}}
LIGNES_HORS_TABLE_OK = ("parent_hash:", "provenance:", "Jointure : pré kept.json final validé",
                        "- Intégrer l'écoute audio à ma routine quotidienne", "- Mesurer l'augmentation du nombre de livres lus par an")
res, avant_apres = [], {}
for k, rel in DOCS.items():
    ra, aa = lignes(AVANT / rel)
    rn, an = lignes(P / "docs" / rel)
    change = {i for i in ra if ra[i] != rn.get(i)}
    res.append((f"{k} : lignes changées = attendues", change == ATTENDU[k], sorted(change ^ ATTENDU[k])))
    res.append((f"{k} : aucune ligne ajoutée ni supprimée", set(ra) == set(rn), sorted(set(ra) ^ set(rn))))
    diff = [l for l in set(an) ^ set(aa) if l.strip()]
    hors = [l[:80] for l in diff if not l.startswith(LIGNES_HORS_TABLE_OK)]
    res.append((f"{k} : hors tableau, seuls en-tête / jointure S-9 / Hors V1 changent", not hors, hors))
    rp, _ = lignes(P / "docs" / PARENT[k])
    manquants = [(i, p) for i in change for p in parents_de(rn[i])
                 if p not in rp and p not in rn and p != "H-001@v1" and not p.startswith("INT-")]
    res.append((f"{k} : parents des lignes changées existent", not manquants, manquants))
    avant_apres[k] = {i: (ra[i], rn[i]) for i in sorted(change)}

srd = (P / "docs/srd/SRD.md").read_text(encoding="utf-8")
mrd = (P / "docs/mrd/MRD.md").read_text(encoding="utf-8")
brd20 = lignes(P / "docs/brd/BRD.md")[0]["BRD-20"]
residus = [r for r, ok in [("« égaux » dans le SRD", "égaux" not in srd), ("« Windows » dans le SRD", "Windows" not in srd),
                           ("« rejet réel de story » dans le SRD", "rejet réel de story" not in srd),
                           ("ancien code 50 dans le SRD", "échec de synthèse d'une phrase" not in srd),
                           ("« substituts et fournisseurs » dans le MRD", "substituts et fournisseurs" not in mrd),
                           ("« routine » dans BRD-20", "routine" not in brd20)] if not ok]
res.append(("aucun résidu de l'ancien texte", not residus, residus))
codes50 = [m.group(0) for m in re.finditer(r"[^|]*\b(code d'erreur 50|50 =)[^;|]*", srd)]
res.append(("code 50 : même sens partout (5 % d'écart)", all("5 %" in c for c in codes50), codes50))

dec = (P / "registres/decisions-chaine.md").read_text(encoding="utf-8")
table, appli = dec.split("## Échantillon")[0], dec.split("## Application")[1]
a_faire = [m.group(1) for m in re.finditer(r"^\| audit-\w+-2 \| [^|]+ \| ([^|]+) \| [^|]+ \| (?:corriger|supprimer) \|", table, re.M)]
tokens = lambda e: re.findall(r"[A-Z]+-\d+|Hors V1 du PRD|Exigences du produit|Liste des passages", e)
non_couverts = [e for e in a_faire if not any(t in appli for t in tokens(e))]
res.append((f"{len(a_faire)} décisions corriger/supprimer : chacune a une ligne d'application", len(a_faire) == 18 and not non_couverts, non_couverts))

for cmd, motif in [(["tests/verrous/rejouer.py"], "bouton OUI"), (["scripts/lineage.py"], '"bouton": "OUI"')]:
    p = subprocess.run([sys.executable, "-X", "utf8", *cmd], cwd=P, capture_output=True, text=True, encoding="utf-8")
    res.append((f"{cmd[0]} : {motif}", motif in p.stdout and '"perimes": []' in p.stdout if "lineage" in cmd[0] else motif in p.stdout, p.stdout.strip().splitlines()[-1][:120]))

print("## Squelette (script)")
for nom, ok, det in res:
    print(f"{'✓' if ok else '✗'} {nom}" + ("" if ok else f" → {det}"))
print(f"Bilan squelette : {sum(o for _, o, _ in res)}/{len(res)}")
if "--juges" not in sys.argv:
    sys.exit(0)

# ---------- 2. chair : 2 juges ----------
audit = (P / "registres/audit-chaine.md").read_text(encoding="utf-8")
horizon = (P / "horizon/2026-12-09-v1.md").read_text(encoding="utf-8")
blocs = []
for k, d in avant_apres.items():
    rp, _ = lignes(P / "docs" / PARENT[k])
    rn, _ = lignes(P / "docs" / DOCS[k])
    for i, (a, n) in d.items():
        par = [rp.get(p) or rn.get(p) for p in parents_de(n)]
        blocs.append(f"### {i}\nAVANT : {a}\nAPRÈS : {n}\nLIGNES PARENTES (⮌) :\n" + "\n".join(x for x in par if x))
diff_hors = []
for k, rel in DOCS.items():
    aa, an = lignes(AVANT / rel)[1], lignes(P / "docs" / rel)[1]
    diff_hors += [f"[{rel}] AVANT : {l}" for l in aa if l not in an and not l.startswith(("parent_hash", "provenance"))]
    diff_hors += [f"[{rel}] APRÈS : {l}" for l in an if l not in aa and not l.startswith(("parent_hash", "provenance"))]
ENTREE = f"""Tu es juge. Tu ne connais rien d'autre que ce texte. N'ouvre aucun fichier.
Contexte : une chaîne de documents (interview → MRD → BRD → PRD → SRD) a été auditée par deux juges (audit-opus-2, audit-sonnet-2).
Pour chaque problème, une décision a été prise (garder, corriger, supprimer, rien). Claude vient d'appliquer les 18 décisions « corriger » ou « supprimer », en changeant parfois la décision (justification donnée dans « Application »).
Règles : l'interview contient les mots de l'utilisateur et n'est pas modifiable. Décision D2 : pas d'horizon v2 avant plus tard. Décision D3 : l'horizon est le 2e parent du BRD et du PRD. Tu ne crées pas de nouvelles exigences : tu juges seulement si chaque correction règle le problème relevé, sans en créer un nouveau (texte sans parent, contradiction, perte d'une réserve).

== AUDIT (problèmes relevés) ==
{audit}

== DÉCISIONS ET APPLICATION ==
{dec}

== HORIZON H-001@v1 ==
{horizon}

== LIGNES CHANGÉES (avant / après / parents) ==
{chr(10).join(blocs)}

== LIGNES HORS TABLEAU CHANGÉES ==
{chr(10).join(diff_hors)}

Réponds UNIQUEMENT par un JSON :
{{"verdicts": [{{"decision": "<élément tel qu'écrit dans la table des décisions, avec le juge>", "verdict": "corrigé|partiel|non corrigé|reclassement justifié|reclassement injustifié", "nouveau_defaut": "<vide ou le défaut créé>", "citation": "<extrait exact, copié mot pour mot du texte ci-dessus, qui fonde ton verdict>", "raison": "<une phrase>"}}],
 "autres": [{{"point": "<défaut vu hors des 18 décisions>", "citation": "<extrait exact>"}}]}}
Un verdict par décision corriger/supprimer (18). Phrases courtes, en français."""
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
REF = norm(ENTREE)
total = 0
for nom, modele in [("juge-opus", "opus"), ("juge-sonnet", "sonnet")]:
    d = AT / nom
    d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        (d / "entree.txt").write_text(ENTREE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--max-budget-usd", "1.50", "--output-format", "json"],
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
    print(f"\n## {nom} ({cout:.2f} $) : {len(data['verdicts'])} verdicts")
    for x in data["verdicts"]:
        cit = "" if norm(x["citation"]) in REF else " (citation introuvable)"
        nd = f" · NOUVEAU DÉFAUT : {x['nouveau_defaut']}" if x.get("nouveau_defaut") else ""
        print(f"- [{x['verdict']}] {x['decision']} — {x['raison']}{nd}{cit}")
    for x in data.get("autres", []):
        cit = "" if norm(x["citation"]) in REF else " (citation introuvable)"
        print(f"- [autre] {x['point']}{cit}")
print(f"\nCoût des 2 juges : {total:.2f} $ · entrée : {len(ENTREE)} caractères")
