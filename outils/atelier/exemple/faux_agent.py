"""Faux agent pour tester atelier.py sans coût (aucun appel à claude).

Usage : ATELIER_AGENT="python <chemin absolu>/faux_agent.py"
Il reçoit le brief sur l'entrée standard, comme le vrai agent, et ignore les options.
FAUX_AGENT_MODE choisit le comportement : ok (défaut), absent, hors-format, fuite.
"""
import glob
import json
import os
import re
import sys

brief = sys.stdin.buffer.read().decode("utf-8")
cible = re.search(r"Écris exactement (sortie/\S+) au format", brief).group(1)
mode = os.environ.get("FAUX_AGENT_MODE", "ok")

entrees = glob.glob("entree/*.json")
if entrees:  # consommateur : lit la liste, écrit les longueurs
    with open(entrees[0], encoding="utf-8") as f:
        fruits = json.load(f)["fruits"]
    contenu = "".join(f"- {x} : {len(x)}\n" for x in fruits)
else:  # producteur : écrit la liste
    contenu = json.dumps({"seance": "exemple", "fruits": ["pomme", "kiwi", "banane"]})

if mode == "hors-format":
    contenu = "ceci ne respecte pas le format\n"
if mode != "absent":
    with open(cible, "w", encoding="utf-8") as f:
        f.write(contenu)
if mode == "fuite":
    with open("../../fuite.txt", "w", encoding="utf-8") as f:
        f.write("écrit hors de sortie/\n")

print(json.dumps({"type": "result", "is_error": False, "total_cost_usd": 0, "result": "faux agent"}))
