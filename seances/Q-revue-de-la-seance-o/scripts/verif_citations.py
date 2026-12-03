"""Verrou étape 3 : chaque citation « ... » d'un fichier existe mot pour mot dans but.md.
Usage : python verif_citations.py but.md fichier1.md [fichier2.md ...]"""
import re
import sys

but = open(sys.argv[1], encoding="utf-8").read()
total = absentes = 0
for chemin in sys.argv[2:]:
    texte = open(chemin, encoding="utf-8").read()
    bloc = None
    for ligne in texte.splitlines():
        if ligne.startswith("## "):
            bloc = ligne[3:].strip()
        m = re.match(r"^Citation : « (.*) »\s*$", ligne)
        if ligne.startswith("Citation") and not m:
            print(f"FORMAT {chemin} [{bloc}] : {ligne}")
            absentes += 1
            continue
        if m:
            total += 1
            if m.group(1) not in but:
                absentes += 1
                print(f"ABSENTE {chemin} [{bloc}] : {m.group(1)}")
print(f"{total - absentes}/{total} citations présentes")
