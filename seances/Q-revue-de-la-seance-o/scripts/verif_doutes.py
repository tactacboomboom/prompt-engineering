"""Verrou étape 6 : chaque cas placé une fois (doute ou isolés), 10 doutes au plus,
champs remplis, 2 ou 3 options, pas de code R/Q/K ni le mot « grille » dans les textes montrés à l'humain.
Usage : python verif_doutes.py cas-gardes.md doutes.md"""
import re
import sys
from collections import Counter

attendus = set(re.findall(r"^## K(\d+)\b", open(sys.argv[1], encoding="utf-8").read(), re.M))
texte = open(sys.argv[2], encoding="utf-8").read()
blocs = re.split(r"^(?=## )", texte, flags=re.M)[1:]
vus, defauts, n_doutes = Counter(), [], 0
for b in blocs:
    titre = b.splitlines()[0]
    m = re.search(r"^Cas : (.*)$", b, re.M)
    ks = re.findall(r"K(\d+)", m.group(1)) if m else []
    vus.update(ks)
    if titre.startswith("## Isolés"):
        if not m:
            defauts.append("Isolés : ligne « Cas » absente")
        continue
    if not re.match(r"## D\d+$", titre.strip()):
        defauts.append(f"EN-TÊTE : {titre}")
        continue
    n_doutes += 1
    if not ks:
        defauts.append(f"{titre} : aucun cas")
    for champ in ("Question", "Exemple", "Option A", "Option B"):
        if not re.search(rf"^{champ} : \S", b, re.M):
            defauts.append(f"{titre} : champ « {champ} » absent ou vide")
    q = re.search(r"^Question : (.*)$", b, re.M)
    if q and not q.group(1).rstrip().endswith("?"):
        defauts.append(f"{titre} : question sans « ? »")
    for ligne in re.findall(r"^(?:Question|Exemple|Option [A-Z]) : .*$", b, re.M):
        if re.search(r"\b[RQK]\d+\b|grille", ligne, re.I):
            defauts.append(f"{titre} : code ou « grille » dans « {ligne[:60]}… »")
    n_opt = len(re.findall(r"^Option [A-Z] : ", b, re.M))
    if not 2 <= n_opt <= 3:
        defauts.append(f"{titre} : {n_opt} options")
manquants = sorted(attendus - set(vus), key=int)
inconnus = sorted(set(vus) - attendus, key=int)
doubles = sorted((k for k, c in vus.items() if c > 1), key=int)
print(f"doutes : {n_doutes} (plafond 10) · cas placés : {len(set(vus) & attendus)} / {len(attendus)}")
if n_doutes > 10:
    defauts.append(f"PLAFOND DÉPASSÉ : {n_doutes} doutes")
for nom, liste in (("MANQUANTS", manquants), ("INCONNUS", inconnus), ("EN DOUBLE", doubles)):
    if liste:
        defauts.append(f"{nom} : K" + ", K".join(liste))
print("\n".join(defauts) if defauts else "aucun défaut")
