"""Verrou étape 5 : chaque cas vise une question de la grille, au plus un cas par question, trois champs remplis.
Usage : python verif_cas.py grille.md cas-limites.md"""
import re
import sys
from collections import Counter

qs = set(re.findall(r"^## Q(\d+)\b", open(sys.argv[1], encoding="utf-8").read(), re.M))
blocs = re.split(r"^(?=## K)", open(sys.argv[2], encoding="utf-8").read(), flags=re.M)[1:]
vus, defauts = Counter(), []
for b in blocs:
    m = re.match(r"## K(\d+) \(Q(\d+)\)", b)
    if not m:
        defauts.append(f"EN-TÊTE : {b.splitlines()[0]}")
        continue
    k, q = m.groups()
    vus[q] += 1
    if q not in qs:
        defauts.append(f"K{k} : Q{q} absente de la grille")
    for champ in ("Cas", "Lecture oui", "Lecture non"):
        if not re.search(rf"^{champ} : \S", b, re.M):
            defauts.append(f"K{k} : champ « {champ} » absent ou vide")
doubles = sorted((q for q, c in vus.items() if c > 1), key=int)
print(f"cas : {len(blocs)} · questions visées : {len(vus)} / {len(qs)}")
if doubles:
    print("PLUS D'UN CAS : Q" + ", Q".join(doubles))
print("\n".join(defauts) if defauts else "aucun défaut de forme")
