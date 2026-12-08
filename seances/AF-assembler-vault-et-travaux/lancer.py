"""Séance AF : lance les agents claude -p isolés et contrôle leur forme.

Usage : python -I -X utf8 lancer.py <dossier_atelier> l1|l2|l2b|juges
Chaque agent : son dossier, son entrée (entree.txt), sa sortie (sortie.json), son coût (cout.json).
Arrêt de la chaîne au premier agent sans sortie valide.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AT = Path(sys.argv[1]).resolve()
ETAPE = sys.argv[2]
CIBLES = (AT / "cibles.json").read_text(encoding="utf-8")

CONSIGNE_L2 = """Tu lis des notes d'un vault de connaissances. L'utilisateur a décrit son système avec des « cibles » : ses mots exacts (P01 à P27) et des tags de concepts (T01 à T41).
Pour CHAQUE note ci-dessous, relève les passages qui apportent une connaissance utile à une cible : ce qui la définit, la précise, l'illustre, en donne une règle, un problème ou une solution. Un mot commun seul ne suffit pas : il faut que le passage parle vraiment de la cible.
Règles :
- "citation" : copie EXACTE d'un passage de la note, sur une seule ligne, 40 à 200 caractères, sans rien changer (ni accents, ni ponctuation).
- "ajout" : une phrase courte qui dit ce que le passage apporte à la cible.
- Au plus 6 liens par note ; prends les plus utiles.
- Chaque note doit apparaître dans la réponse, même sans lien ("liens": []).
Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{"notes": [{"note": "N001", "liens": [{"cible": "P03", "citation": "...", "ajout": "..."}]}]}

CIBLES :
""" + CIBLES

CONSIGNE_L1 = """Chaque élément relie une « pièce » (mots exacts de l'utilisateur décrivant son système) à un fichier de ses travaux, avec des extraits de ce fichier.
Question pour chaque élément : d'après les extraits, ce fichier est-il un travail qui porte vraiment sur cette pièce (et pas une simple coïncidence de mot) ?
Réponds "oui" ou "non" pour chaque id, sans en oublier un seul.
Réponds UNIQUEMENT par un JSON valide, sans texte autour : {"verdicts": [{"id": "Q001", "verdict": "oui"}]}

CIBLES (pour le sens des pièces) :
""" + CIBLES + "\n\nÉLÉMENTS :\n"

CONSIGNE_L2B = """Chaque élément propose un lien entre un passage d'une note et une « cible » (mots exacts de l'utilisateur décrivant son système, ou tag de concept).
Question pour chaque élément : le passage apporte-t-il vraiment une connaissance sur cette cible (et pas une simple coïncidence de mot) ?
Réponds "oui" ou "non" pour chaque id, sans en oublier un seul.
Réponds UNIQUEMENT par un JSON valide, sans texte autour : {"verdicts": [{"id": "D0001", "verdict": "oui"}]}

CIBLES :
""" + CIBLES + "\n\nÉLÉMENTS :\n"


CONSIGNE_L4 = """L'utilisateur a décrit son système de tête en 27 pièces (P01 à P27, ses mots exacts, rangés en blocs). Ensuite, pendant des mois, il a travaillé sans cadre : ses notes (vault) et ses travaux sont cités ci-dessous, pièce par pièce, puis par tag du vault.
But : compléter sa vision en la renforçant, ou mettre en évidence où il s'est trompé.
Pour CHAQUE pièce P01 à P27 :
- "verdict" : "renforce" (les travaux confirment et précisent), "contredit" (les travaux montrent autre chose), "mixte", ou "trou" (presque rien dans les travaux).
- "renforts" : 1 à 3 phrases courtes, ce que les travaux ajoutent de plus important à sa pièce.
- "erreurs" : où sa pièce est fausse, mal placée ou mal nommée selon les travaux ; [] si aucune. Chaque erreur : {"dit": ce que dit la pièce, "travaux": ce que montrent les travaux, "citation": copie EXACTE d'une citation entre « » du document, "source": le chemin cité à côté}.
Puis "absents" : jusqu'à 10 notions importantes dans les travaux ou les tags, qu'aucune pièce ne dit (chacune : {"notion", "citation", "source"}).
Sois honnête : ne force ni renfort ni erreur. Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{"pieces": [{"piece": "P01", "verdict": "...", "renforts": ["..."], "erreurs": []}], "absents": []}

DOCUMENT :
"""


CONSIGNE_L5 = """L'utilisateur a décrit son système en 6 blocs et 27 pièces (ses mots exacts, dans CIBLES : P01 à P27 avec leur bloc). Il a oublié de citer des concepts qu'il a pourtant notés dans son vault : les tags T01 à T41, avec leurs passages cités ci-dessous.
Les 6 blocs : "Étape 1", "Étape 2", "Étape 3", "Jointures", "Fuites du tronc", "Humain + IA".
Pour CHAQUE tag T01 à T41, d'après ses passages :
- "bloc" : le bloc où il renforce le plus le système (un des 6, écrit exactement), ou "aucun" si les passages ne permettent pas de le placer.
- "piece" : la pièce qu'il renforce le plus (P01 à P27), ou "nouvelle" s'il est une pièce à part entière du bloc, ou "aucune".
- "role" : une phrase courte, ce que ce tag apporte au système, en mots simples.
Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{"tags": [{"tag": "T01", "bloc": "...", "piece": "...", "role": "..."}]}

CIBLES :
""" + CIBLES + "\n\nPASSAGES PAR TAG :\n"


CONSIGNE_L6 = """L'utilisateur a décrit son système en 6 blocs et 27 pièces (ses mots exacts, dans CIBLES : P01 à P27 avec leur bloc). Il veut y ajouter une source : la fiche ci-dessous, 22 propriétés des IA et de Claude Code, numérotées P1 à P22 DANS LA FICHE (attention : ce ne sont pas les pièces P01 à P27). Dans ta réponse, la propriété P1 de la fiche s'appelle S01, P2 → S02, ..., P22 → S22.
Les 6 blocs : "Étape 1", "Étape 2", "Étape 3", "Jointures", "Fuites du tronc", "Humain + IA".
Pour CHAQUE propriété S01 à S22 :
- "titre" : son titre dans la fiche, recopié.
- "fiabilite" : sa fiabilité dans la fiche, recopiée.
- "bloc" : le bloc du système où elle sert le plus (un des 6, écrit exactement).
- "piece" : la pièce qu'elle renforce le plus (P01 à P27), ou "aucune".
- "usage" : une phrase courte, ce que le système doit en faire, en mots simples.
Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{"proprietes": [{"id": "S01", "titre": "...", "fiabilite": "...", "bloc": "...", "piece": "...", "usage": "..."}]}

CIBLES :
""" + CIBLES + "\n\nFICHE :\n"


def lancer(nom: str, modele: str, texte: str, ids_attendus: set, cle: str, champ: str) -> dict:
    d = AT / "agents" / nom
    d.mkdir(parents=True, exist_ok=True)
    sortie = d / "sortie.json"
    if sortie.exists():
        return json.loads((d / "cout.json").read_text(encoding="utf-8"))
    (d / "entree.txt").write_text(texte, encoding="utf-8")
    env = dict(os.environ, CLAUDE_CODE_MAX_OUTPUT_TOKENS="64000")
    p = subprocess.run(
        ["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
         "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"],
        input=texte, capture_output=True, text=True, encoding="utf-8", cwd=d, env=env, timeout=3600)
    (d / "brut.txt").write_text(p.stdout + "\n---STDERR---\n" + p.stderr, encoding="utf-8")
    meta = json.loads(p.stdout)
    res = meta["result"].strip()
    res = re.sub(r"^```(?:json)?\s*|\s*```$", "", res)
    data = json.loads(res)
    rendus = {x[champ] for x in data[cle]}
    manquants = ids_attendus - rendus
    if manquants:
        raise SystemExit(f"ARRÊT {nom} : {len(manquants)} ids manquants sur {len(ids_attendus)}")
    sortie.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    cout = {"agent": nom, "modele": modele, "cout_usd": meta.get("total_cost_usd"), "modeles": list(meta.get("modelUsage", {}))}
    (d / "cout.json").write_text(json.dumps(cout), encoding="utf-8")
    print(f"ok {nom} {modele} {cout['cout_usd']:.2f} $ ({len(rendus)} ids)", flush=True)
    return cout


def lots_par(items, n):
    return [items[i:i + n] for i in range(0, len(items), n)]


taches = []
if ETAPE == "l2":
    notes = json.loads((AT / "l2/notes.json").read_text(encoding="utf-8"))
    for j in range(1, 9):
        lot = (AT / f"l2/lot{j}.txt").read_text(encoding="utf-8")
        ids = {n for n, v in notes.items() if v["lot"] == j}
        for m in ("opus", "sonnet"):
            taches.append((f"l2-lot{j}-{m}", m, CONSIGNE_L2 + "\n\nNOTES :\n" + lot, ids, "notes", "note"))
elif ETAPE == "l4":
    version = (Path(sys.argv[3]) / "prive/2026-12-08-AF-version-renforcee.md").read_text(encoding="utf-8")
    ids = {f"P{i:02d}" for i in range(1, 28)}
    for m in ("opus", "sonnet"):
        taches.append((f"l4-{m}", m, CONSIGNE_L4 + version, ids, "pieces", "piece"))
elif ETAPE in ("l5", "l5f"):
    version = (Path(sys.argv[3]) / "prive/2026-12-08-AF-version-renforcee.md").read_text(encoding="utf-8")
    tags = version[version.index("## T01"):]
    ids = {f"T{i:02d}" for i in range(1, 42)}
    for m in (("fable",) if ETAPE == "l5f" else ("opus", "sonnet")):
        taches.append((f"l5-{m}", m, CONSIGNE_L5 + tags, ids, "tags", "tag"))
elif ETAPE == "l6":
    fiche = (Path(sys.argv[3]) / "../../PROMPT ENGINEERING/3 - SOURCES/fiche-sport.md").resolve().read_text(encoding="utf-8")
    ids = {f"S{i:02d}" for i in range(1, 23)}
    for m in ("opus", "sonnet", "fable"):
        taches.append((f"l6-{m}", m, CONSIGNE_L6 + fiche, ids, "proprietes", "id"))
elif ETAPE in ("l1", "l2b", "juges"):
    fichier = {"l1": "l1/entree.json", "l2b": "l2b/entree.json", "juges": "juges/entree.json"}[ETAPE]
    items = json.loads((AT / fichier).read_text(encoding="utf-8"))
    consigne = CONSIGNE_L1 if ETAPE == "l1" else CONSIGNE_L2B
    modeles = {"l1": ["fable"], "l2b": ["fable"], "juges": ["opus", "sonnet"]}[ETAPE]
    for m in modeles:
        for k, part in enumerate(lots_par(items, 100), 1):
            taches.append((f"{ETAPE}-{k}-{m}", m, consigne + json.dumps(part, ensure_ascii=False, indent=1),
                           {x["id"] for x in part}, "verdicts", "id"))

with ThreadPoolExecutor(max_workers=4) as ex:
    couts = list(ex.map(lambda t: lancer(*t), taches))
print(f"{ETAPE} : {len(couts)} agents, {sum(c['cout_usd'] or 0 for c in couts):.2f} $")
