"""Construit briefs/NN-role.md = consigne + textes sources recopiés tels quels (aucune saisie à la main)."""
import os, re, sys
ici = os.path.dirname(os.path.abspath(__file__))
demande, horizon, claude_md = sys.argv[1:4]
lire = lambda p: open(p, encoding="utf-8").read().strip()
existant = "\n".join(l for l in lire(claude_md).splitlines() if l.startswith("- Horizon :"))
if not existant:
    sys.exit("ARRÊT : ligne « - Horizon : » introuvable dans " + claude_md)
sources = ("\n\n---\nDEMANDE (mots exacts de l'utilisateur) :\n\n" + lire(demande)
           + "\n\n---\nHORIZON (mots exacts de l'utilisateur, fichier horizon/2026-12-04.md) :\n\n" + lire(horizon)
           + "\n\n---\nEXISTANT (convention actuelle du projet, pas une exigence) :\n\n" + existant + "\n")
os.makedirs(os.path.join(ici, "briefs"), exist_ok=True)
for nom in sorted(os.listdir(os.path.join(ici, "consignes"))):
    with open(os.path.join(ici, "briefs", nom), "w", encoding="utf-8") as f:
        f.write(lire(os.path.join(ici, "consignes", nom)) + sources)
    print("brief :", nom)
