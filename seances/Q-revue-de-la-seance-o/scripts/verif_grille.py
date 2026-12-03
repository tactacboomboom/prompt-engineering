"""Verrou étape 4 : forme de la grille et correspondance un pour un avec les critères.
Usage : python verif_grille.py criteres.md grille.md"""
import re
import sys
from collections import Counter

crit = re.findall(r"^## R(\d+)\b", open(sys.argv[1], encoding="utf-8").read(), re.M)
blocs = re.split(r"^(?=## Q)", open(sys.argv[2], encoding="utf-8").read(), flags=re.M)[1:]
interdits = ("Quel", "Quelle", "Quels", "Quelles", "Comment", "Combien", "Pourquoi", "Où", "Qui")
defauts, vus, lots = [], Counter(), Counter()
for b in blocs:
    m = re.match(r"## Q(\d+) \(R(\d+)\)", b)
    if not m:
        defauts.append(f"EN-TÊTE : {b.splitlines()[0]}")
        continue
    q, r = m.groups()
    vus[r] += 1
    if q != r:
        defauts.append(f"Q{q} : numéro différent de R{r}")
    qu = re.search(r"^Question : (.+)$", b, re.M)
    pr = re.search(r"^Preuve attendue : (.+)$", b, re.M)
    lo = re.search(r"^Lot : (L\d+)\s*$", b, re.M)
    if not qu or not qu.group(1).strip().endswith("?"):
        defauts.append(f"Q{q} : question absente ou sans « ? »")
    elif qu.group(1).split()[0].strip("«»").rstrip(",") in interdits:
        defauts.append(f"Q{q} : question ouverte ({qu.group(1).split()[0]})")
    elif re.search(r"\bou\b[^?]*\?\s*$", qu.group(1)) and qu.group(1).count(" ou ") and " ou non" not in qu.group(1):
        defauts.append(f"Q{q} : « ou » à vérifier (alternative ?) : {qu.group(1)}")
    if not pr or not pr.group(1).strip():
        defauts.append(f"Q{q} : preuve attendue absente")
    if not lo:
        defauts.append(f"Q{q} : lot absent")
    else:
        lots[lo.group(1)] += 1
manquants = sorted(set(crit) - set(vus), key=int)
doubles = sorted((k for k, c in vus.items() if c > 1), key=int)
inconnus = sorted(set(vus) - set(crit), key=int)
gros = {k: c for k, c in lots.items() if c > 10}
print(f"critères : {len(crit)} · questions : {len(blocs)} · lots : {len(lots)} {dict(sorted(lots.items(), key=lambda x: int(x[0][1:])))}")
for nom, l in (("MANQUANTS R", manquants), ("EN DOUBLE R", doubles), ("INCONNUS R", inconnus)):
    if l:
        print(nom, ", ".join(l))
if gros:
    print("LOTS DE PLUS DE 10 :", gros)
print("\n".join(defauts) if defauts else "aucun défaut de forme")
