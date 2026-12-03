"""Verrou étape 3 : chaque candidat de A et de B apparaît exactement une fois dans la sélection
(ligne « Origine : » ou section « Écartés »), et aucun identifiant inconnu n'y figure.
Usage : python verif_selection.py criteres-A.md criteres-B.md selection.md"""
import re
import sys
from collections import Counter

candidats = set()
for lettre, chemin in (("A", sys.argv[1]), ("B", sys.argv[2])):
    for n in re.findall(r"^## C(\d+)\b", open(chemin, encoding="utf-8").read(), re.M):
        candidats.add(f"{lettre}·C{n}")

sel = open(sys.argv[3], encoding="utf-8").read()
vus = Counter(re.findall(r"\b([AB])·C(\d+)\b", sel))
vus = Counter({f"{l}·C{n}": c for (l, n), c in vus.items()})

manquants = sorted(candidats - set(vus))
doubles = sorted(k for k, c in vus.items() if c > 1)
inconnus = sorted(set(vus) - candidats)
retenus = len(re.findall(r"^## R\d+", sel, re.M))
print(f"candidats : {len(candidats)} · placés une fois : {len(candidats) - len(manquants) - len(doubles)}"
      f" · retenus : {retenus}")
for nom, liste in (("MANQUANTS", manquants), ("EN DOUBLE", doubles), ("INCONNUS", inconnus)):
    if liste:
        print(nom, ", ".join(liste))
