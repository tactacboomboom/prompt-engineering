"""Séance AG : producteurs vierges → fusion → 2 juges, avec contrôles de forme par script.

Usage : python -I -X utf8 ag.py <racine_projet> <atelier> producteurs|fusion|juges|bilan
"""
import json
import os
import random
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

R, AT, ETAPE = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), sys.argv[3]
S = R / "seances/AG-ossature-du-systeme"
lit = lambda p: Path(p).read_text(encoding="utf-8")
NOTIONS = lit(S / "notions.json")
SOURCES = ("HORIZON DE L'UTILISATEUR (ses mots) :\n" + lit(R / "horizon/2026-12-05.md")
           + "\n\nDEMANDE DU JOUR (ses mots) :\n" + lit(R / "micro/2026-12-08-AG.md")
           + "\n\nNOTIONS QU'IL VEUT (ses mots) :\n" + NOTIONS
           + "\n\nSON SYSTÈME, VERSION 2 (pièces, tags et propriétés des IA, par bloc) :\n"
           + lit(R / "seances/AF-assembler-vault-et-travaux/2026-12-08-AF-systeme-v2.md")
           + "\n\nSCRUM GUIDE 2020 (texte officiel ; il ne définit ni DoR ni vélocité, qui sont des pratiques courantes hors du guide) :\n"
           + lit(AT / "guide.md"))

SCHEMA = """{"etapes": [{"n": 1, "phase": "...", "nom": "...", "but": "...", "acteur": "humain|agent|script",
 "entree": "...", "sortie": "fichier ou artefact produit", "ecran": "ce que l'écran du SaaS montre à l'utilisateur",
 "bouton": "condition vérifiable pour passer à l'étape suivante", "deterministe": true,
 "fuite": "ce qui peut se perdre ou dériver ici, ou \\"aucune\\"", "controle": {"quoi": "...", "type": "script|juge|humain", "compare_a": "..."},
 "repo": "branche, dossier, fichier, commit", "lineage": "à quoi la sortie est reliée en amont, et comment c'est vérifié",
 "scrum": "rôle, événement ou artefact Scrum concerné, ou \\"aucun\\"", "notions": ["N01"]}],
 "transverses": [{"nom": "...", "role": "...", "etapes": [1, 2]}]}"""

CONSIGNE_PROD = f"""Tu conçois l'ossature d'un système de travail humain + IA (Claude Code), étape par étape : de l'horizon de l'utilisateur (une phrase) jusqu'à la mise en œuvre avec Claude Code, la clôture et le retour du réel. Il veut en faire un SaaS : un écran par étape, un bouton pour passer à la suite.
Exigences de l'utilisateur, à respecter :
- au moins 15 étapes ; détaillé (étapes subsidiaires, contrôles, mécanismes) ;
- toute étape faite par un agent conversationnel fuit (non déterministe) : nomme la fuite et le contrôle qui la borne ; préfère un script quand c'est possible ;
- les transverses (scripts, CI, hooks, gestion du repository, linéage) sont explicites ;
- la partie « ticket du jour » est détaillée avec Scrum (Scrum Guide 2020 ci-dessous) : rôles (surtout le PO), événements, Product Goal, Sprint Goal, DoR, DoD, vélocité, priorisation du backlog, rédaction des tickets ;
- le linéage de bout en bout (horizon → … → ticket → commit), et ses propres fuites.
Appuie-toi sur ses sources ci-dessous ; n'invente pas de besoin qu'il n'a pas. Chaque étape cite les notions (N01…N24) qu'elle sert.
Réponds UNIQUEMENT par un JSON valide, sans texte autour, au format :
{SCHEMA}

SOURCES :
"""

CONSIGNE_FUSION = f"""Voici 5 ossatures d'un même système (O1 à O5), écrites indépendamment à partir des mêmes besoins de l'utilisateur (sources ci-dessous). Fusionne-les en UNE ossature, la meilleure possible :
- garde toute étape, tout contrôle et tout transverse qui sert un besoin de l'utilisateur, même s'il n'apparaît que dans une ossature ; supprime les doublons ;
- ordre logique, au moins 15 étapes ; chaque étape garde tous les champs du format ;
- ajoute à chaque étape "sources" : la liste des ossatures qui la contiennent (ex. ["O1", "O4"]) ;
- n'invente rien qui ne soit dans aucune ossature, sauf pour couvrir une notion N01…N24 restée sans étape (marque alors "sources": ["fusion"]).
Réponds UNIQUEMENT par un JSON valide, sans texte autour, au format (avec "sources" en plus dans chaque étape) :
{SCHEMA}

SOURCES DE L'UTILISATEUR :
""" + SOURCES

CONSIGNE_JUGE = """Voici les notions d'un utilisateur (ses mots exacts, N01 à N24) et une ossature de système en étapes numérotées.
Pour CHAQUE notion : quelles étapes la traitent vraiment (pas une simple mention) ? "couvert" = "oui" si au moins une étape la traite vraiment, sinon "non".
Réponds UNIQUEMENT par un JSON valide, sans texte autour : {"liens": [{"notion": "N01", "etapes": [1, 3], "couvert": "oui"}]}

NOTIONS :
""" + NOTIONS + "\n\nOSSATURE :\n"


def lancer(nom, modele, texte, verifier):
    d = AT / "agents" / nom
    d.mkdir(parents=True, exist_ok=True)
    if (d / "sortie.json").exists():
        return json.loads(lit(d / "cout.json"))
    (d / "entree.txt").write_text(texte, encoding="utf-8")
    p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                        "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"],
                       input=texte, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=3600,
                       env=dict(os.environ, CLAUDE_CODE_MAX_OUTPUT_TOKENS="64000"))
    (d / "brut.txt").write_text(p.stdout + "\n---STDERR---\n" + p.stderr, encoding="utf-8")
    meta = json.loads(p.stdout)
    data = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", meta["result"].strip()))
    verifier(nom, data)
    (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    cout = {"agent": nom, "cout_usd": meta.get("total_cost_usd")}
    (d / "cout.json").write_text(json.dumps(cout), encoding="utf-8")
    print(f"ok {nom} {cout['cout_usd']:.2f} $", flush=True)
    return cout


CHAMPS = ["n", "phase", "nom", "acteur", "sortie", "ecran", "bouton", "deterministe", "fuite", "controle", "repo", "lineage", "scrum", "notions"]


def verif_ossature(nom, data):
    e = data["etapes"]
    if len(e) < 15:
        raise SystemExit(f"ARRÊT {nom} : {len(e)} étapes (< 15)")
    for x in e:
        manque = [c for c in CHAMPS if c not in x or x[c] in ("", None)]
        if manque:
            raise SystemExit(f"ARRÊT {nom} : étape {x.get('n')} sans {manque}")
        if x["acteur"] == "agent" and (x["fuite"] == "aucune" or not x["controle"].get("quoi")):
            raise SystemExit(f"ARRÊT {nom} : étape agent {x['n']} sans fuite ou sans contrôle")


def verif_juge(nom, data):
    ids = {n["id"] for n in json.loads(NOTIONS)}
    rendus = {l["notion"] for l in data["liens"]}
    if ids - rendus:
        raise SystemExit(f"ARRÊT {nom} : notions manquantes {sorted(ids - rendus)}")


def ossature_texte(data):
    return json.dumps(data["etapes"], ensure_ascii=False, indent=1)


if ETAPE == "producteurs":
    taches = [(f"prod-{m}-{k}", m, CONSIGNE_PROD + SOURCES, verif_ossature) for m in ("opus", "sonnet") for k in (1, 2)]
elif ETAPE == "fusion":
    oss = [json.loads(lit(AT / f"agents/prod-{m}-{k}/sortie.json")) for m in ("opus", "sonnet") for k in (1, 2)]
    textes = [json.dumps(o, ensure_ascii=False, indent=1) for o in oss] + [lit(S / "ossature-ia.txt")]
    random.seed(20261208)
    ordre = list(range(5))
    random.shuffle(ordre)
    (AT / "fusion-ordre.json").write_text(json.dumps({f"O{i + 1}": ["prod-opus-1", "prod-opus-2", "prod-sonnet-1", "prod-sonnet-2", "ia"][j]
                                                      for i, j in enumerate(ordre)}), encoding="utf-8")
    bloc = "\n\n".join(f"=== O{i + 1} ===\n{textes[j]}" for i, j in enumerate(ordre))
    taches = [("fusion-opus", "opus", CONSIGNE_FUSION + "\n\nLES 5 OSSATURES :\n" + bloc, verif_ossature)]
elif ETAPE == "juges":
    f = json.loads(lit(AT / "agents/fusion-opus/sortie.json"))
    taches = [(f"juge-{m}", m, CONSIGNE_JUGE + ossature_texte(f), verif_juge) for m in ("opus", "sonnet")]
elif ETAPE == "bilan":
    f = json.loads(lit(AT / "agents/fusion-opus/sortie.json"))
    j = [{l["notion"]: l for l in json.loads(lit(AT / f"agents/juge-{m}/sortie.json"))["liens"]} for m in ("opus", "sonnet")]
    deux = [n for n in j[0] if j[0][n]["couvert"] == "oui" and j[1][n]["couvert"] == "oui"]
    agents = sum(1 for x in f["etapes"] if x["acteur"] == "agent")
    print(f"étapes {len(f['etapes'])} · agent {agents} · transverses {len(f.get('transverses', []))} · notions couvertes (2 juges) {len(deux)}/24 ·"
          f" non couvertes : {[n for n in j[0] if n not in deux]}")
    taches = []
with ThreadPoolExecutor(max_workers=4) as ex:
    couts = list(ex.map(lambda t: lancer(*t), taches))
if couts:
    print(f"{ETAPE} : {len(couts)} agents, {sum(c['cout_usd'] or 0 for c in couts):.2f} $")
