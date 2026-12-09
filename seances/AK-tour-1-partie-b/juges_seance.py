"""Juges de la séance AK : 2 agents -p lisent la conversation filtrée et listent ce qui a été mal fait ou oublié.
Usage : python -I -X utf8 juges_seance.py <session.jsonl> <racine_projet> <atelier>
"""
import json
import re
import subprocess
import sys
from pathlib import Path

JS, R, AT = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
S = R / "seances/AK-tour-1-partie-b"


def texte_de(c):
    if isinstance(c, str):
        return c
    out = []
    for b in c:
        t = b.get("type")
        if t == "text":
            out.append(b["text"])
        elif t == "tool_use":
            out.append(f"[OUTIL {b['name']}] " + json.dumps(b["input"], ensure_ascii=False)[:600])
        elif t == "tool_result":
            r = b.get("content")
            r = r if isinstance(r, str) else " ".join(x.get("text", "") for x in (r or []) if isinstance(x, dict))
            out.append("[RÉSULTAT] " + r[:600])
    return "\n".join(out)


lignes = []
for l in JS.read_text(encoding="utf-8").splitlines():
    e = json.loads(l)
    if e.get("type") not in ("user", "assistant") or e.get("isMeta"):
        continue
    t = texte_de(e["message"]["content"])
    t = re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S).strip()
    if t:
        lignes.append(f"### {e['type'].upper()}\n{t}")
conv = "\n\n".join(lignes)
if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", conv):
    sys.exit("ARRÊT : une adresse e-mail dans l'extrait")
etapes = (R / "seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md").read_text(encoding="utf-8").split("## B. Protocole IA")[1].split("## C. Chaîne de doc")[0]
kernel = (R / "seances/AJ-tour-1-etapes-1-a-8/kernel-AK.md").read_text(encoding="utf-8")

CONSIGNE = f"""Tu es juge. Voici une séance de travail entre un utilisateur et une IA (Claude Code).
La séance devait faire passer un petit projet par les étapes 9 et 10 d'un système (texte des étapes ci-dessous), selon la note de passation (kernel) ci-dessous et les demandes de l'utilisateur dans la conversation.

Ta tâche : lister ce que l'IA a MAL FAIT ou OUBLIÉ, jugé SEULEMENT contre : (a) les demandes de l'utilisateur dans la conversation, (b) le kernel, (c) le texte des étapes 9 et 10. N'invente pas d'exigence nouvelle.
Pour chaque point : "etape" (9 ou 10, ou "orchestration" si le point ne relève d'aucune étape), "type" ("mal fait" ou "oublié"), "point" (une phrase), "citation" (un passage recopié EXACTEMENT, 5 à 30 mots, depuis la conversation ou le texte des étapes, qui prouve le point), "gravite" ("haute", "moyenne", "basse").

Réponds UNIQUEMENT par un JSON valide, sans texte autour : {{"points": [{{"etape": "9", "type": "oublié", "point": "...", "citation": "...", "gravite": "moyenne"}}]}}

=== KERNEL ===
{kernel}

=== TEXTE DES ÉTAPES (B. Protocole IA) ===
{etapes}

=== CONVERSATION ===
{conv}"""

ref = conv + etapes + kernel
norm = lambda s: re.sub(r"\s+", " ", s).strip()
REF = norm(ref)
total = 0.0
for nom, modele in (("juge-seance-opus", "opus"), ("juge-seance-sonnet", "sonnet")):
    d = AT / "agents" / nom
    d.mkdir(parents=True, exist_ok=True)
    if not (d / "sortie.json").exists():
        (d / "entree.txt").write_text(CONSIGNE, encoding="utf-8")
        p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                            "--output-format", "json"],
                           input=CONSIGNE, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
        if p.returncode != 0:
            sys.exit(f"ARRÊT {nom} : {p.stderr[:300]}")
        meta = json.loads(p.stdout)
        data = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", meta["result"].strip()))
        (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        (d / "cout.json").write_text(json.dumps({"cout_usd": meta.get("total_cost_usd")}), encoding="utf-8")
    data = json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    cout = json.loads((d / "cout.json").read_text(encoding="utf-8"))["cout_usd"]
    total += cout
    ok = [x for x in data["points"] if norm(x["citation"]) in REF]
    print(f"\n## {nom} ({cout:.2f} $) : {len(data['points'])} points, citations exactes {len(ok)}")
    for i, x in enumerate(data["points"], 1):
        print(f"{i}. [{x['etape']}|{x['type']}|{x['gravite']}]{'' if x in ok else ' (citation introuvable)'} {x['point']}")
print(f"\nCoût des 2 juges : {total:.2f} $ · taille de l'entrée : {len(CONSIGNE)} caractères")
