"""Construit briefs/NN-role.md = consigne + textes sources recopiés tels quels (aucune saisie à la main).

Usage : python generer_briefs.py <demande.md> <horizon.md> <porte.md>
"""
import os, sys
ici = os.path.dirname(os.path.abspath(__file__))
demande, horizon, porte = sys.argv[1:4]
lire = lambda p: open(p, encoding="utf-8").read().strip()
sources = ("\n\n---\nDEMANDE (mots exacts de l'utilisateur) :\n\n" + lire(demande)
           + "\n\n---\nHORIZON (mots exacts de l'utilisateur, fichier " + os.path.basename(horizon) + ") :\n\n" + lire(horizon)
           + "\n\n---\nPORTE (critères que le micro but doit passer, validés par l'utilisateur) :\n\n" + lire(porte) + "\n")
os.makedirs(os.path.join(ici, "briefs"), exist_ok=True)
for nom in sorted(os.listdir(os.path.join(ici, "consignes"))):
    with open(os.path.join(ici, "briefs", nom), "w", encoding="utf-8") as f:
        f.write(lire(os.path.join(ici, "consignes", nom)) + sources)
    print("brief :", nom)
