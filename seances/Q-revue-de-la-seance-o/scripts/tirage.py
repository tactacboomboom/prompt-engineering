"""Étape 9 : tirer au sort des éléments du livrable, ni choisis par l'IA ni par l'humain.
La graine est l'empreinte SHA-256 du livrable : le tirage est reproductible et fixé avant de connaître les éléments.
Usage : python tirage.py revue-O.md [n_lignes_tableau] [n_fuites] [n_changements]
Éléments : lignes de tableau Markdown (hors en-têtes et séparateurs) contenant un chiffre,
puis titres de niveau 3 ou plus (### …) de la partie fuites et de la partie changements."""
import hashlib
import random
import re
import sys

chemin = sys.argv[1]
n_l, n_f, n_c = (int(x) for x in (sys.argv[2:5] + ["3", "3", "3"][len(sys.argv[2:5]):]))
brut = open(chemin, "rb").read()
graine = hashlib.sha256(brut).hexdigest()
rng = random.Random(graine)
texte = brut.decode("utf-8")

# Parties de niveau 2
parties, courant = {}, "début"
for ligne in texte.splitlines():
    if ligne.startswith("## "):
        courant = ligne[3:].strip()
    parties.setdefault(courant, []).append(ligne)


def partie(mot):
    return [p for p in parties if mot in p.lower()]


lignes_tab = [l for p in partie("métrique") for l in parties[p]
              if re.match(r"^\| *(Étape|Ouverture|Clôture|Après)", l)]


def elements(mot):
    out = []
    for p in partie(mot):
        lignes = parties[p]
        titres = [l for l in lignes if re.match(r"^#{3,} ", l)]
        out += titres or [l for l in lignes if re.match(r"^\s*(-|\d+\.) ", l) or (l.startswith("|") and re.search(r"\w", l))]
    return out


print(f"graine : {graine}")
for nom, pool, n in (("Lignes de tableau", lignes_tab, n_l),
                     ("Fuites", [l for p in partie("fuite") for l in parties[p] if re.match(r"^\| *[IS]\d", l)], n_f),
                     ("Changements", elements("changement"), n_c)):
    tir = rng.sample(pool, min(n, len(pool))) if pool else []
    print(f"\n## {nom} (pool : {len(pool)}, tirés : {len(tir)})")
    for t in tir:
        print("- " + t.strip()[:300])
