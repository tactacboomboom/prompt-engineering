"""Faux agent de l'étape 01 : dépose tel quel le micro but validé par l'utilisateur (aucun appel à claude).

Usage : DEPOSER_SOURCE="<chemin du micro but>" ATELIER_AGENT="python <chemin sans espace>/deposer.py" (le lanceur coupe les chemins à l'espace)
"""
import json
import os
import re
import shutil
import sys

brief = sys.stdin.buffer.read().decode("utf-8")
cible = re.search(r"Écris exactement (sortie/\S+) au format", brief).group(1)
shutil.copy(os.environ["DEPOSER_SOURCE"], cible)
print(json.dumps({"type": "result", "is_error": False, "total_cost_usd": 0, "result": "dépôt"}))
