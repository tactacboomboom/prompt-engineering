"""Vérifie que chaque citation "..." d'une sortie figure mot pour mot dans la DEMANDE ou l'HORIZON.

Usage : python verifier_citations.py <demande.md> <horizon.md> <sortie.md> [...]
Tolérances : espaces multiples, apostrophes et guillemets typographiques. Rien d'autre.
Code 0 si toutes les citations sont trouvées, 1 sinon.
"""
import re
import sys


def normaliser(t):
    t = t.replace("’", "'").replace("«", "").replace("»", "")
    return re.sub(r"\s+", " ", t).strip().lower()


def main():
    demande, horizon, *sorties = sys.argv[1:]
    sources = normaliser(open(demande, encoding="utf-8").read() + " \n " + open(horizon, encoding="utf-8").read())
    absentes = 0
    for sortie in sorties:
        for n, ligne in enumerate(open(sortie, encoding="utf-8"), 1):
            champs = [c.strip() for c in ligne.split("|")]
            if champs[0].startswith("E"):
                cites = champs[3:4]  # E<n> | "élément" | décision | "citation" | raison
            elif champs[0] == "MANQUE":
                cites = champs[1:2]
            elif len(champs) > 2 and champs[1].startswith("RETENU"):
                cites = champs[2:3]
            else:
                cites = []
            for c in cites:
                texte = c.strip('"').strip()
                if not texte:
                    continue
                if normaliser(texte) not in sources:
                    absentes += 1
                    print(f"ABSENTE {sortie}:{n} : {texte}")
    print(f"citations absentes : {absentes}")
    return 1 if absentes else 0


if __name__ == "__main__":
    sys.exit(main())
