"""Passe 3 : briefs/NN-role.md = consigne + textes sources recopiés tels quels (aucune saisie à la main).

Usage : python generer_briefs.py <demande.md> <horizon.md> <CLAUDE.md projet> <dossier sorties> <architecture atelier T>
Le réviseur voit la V2 et ses deux verdicts ; les juges ne voient pas les verdicts précédents.
"""
import os
import sys

ici = os.path.dirname(os.path.abspath(__file__))
demande, horizon, claude_md, sorties, atelier = sys.argv[1:6]


def lire(p):
    if not os.path.isfile(p):
        sys.exit("ARRÊT : fichier manquant " + p)
    with open(p, encoding="utf-8") as f:
        return f.read().strip()


def bloc(titre, texte):
    return f"\n\n---\n{titre} :\n\n{texte}"


existant = "\n".join(l for l in lire(claude_md).splitlines() if l.startswith("- Horizon :"))
if not existant:
    sys.exit("ARRÊT : ligne « - Horizon : » introuvable")
s = lambda n: os.path.join(sorties, n)
commun = (bloc("DEMANDE (mots exacts de l'utilisateur)", lire(demande))
          + bloc("HORIZON (mots exacts de l'utilisateur, fichier horizon/2026-12-04.md)", lire(horizon))
          + bloc("EXISTANT (convention actuelle du projet, pas une exigence)", existant)
          + bloc("QUESTIONS (passe 1, étape éclater)", lire(s("u-buts_01-questions-buts.md")))
          + bloc("TRANCHE (passe 1, sens retenus ; Q13 tranchée depuis par l'utilisateur : option b)",
                 lire(s("u-buts_02-tranche-buts.md")))
          + bloc("ATELIER (architecture de l'atelier, séance T ; source pour le résumé, pas une exigence)",
                 lire(atelier)))
reviseur = (bloc("ARCHITECTURE V2", lire(s("u-buts2_01-architecture-buts.md")))
            + bloc("VERDICT A (juge indépendant sur la V2)", lire(s("u-buts2_02-verdict-buts.md")))
            + bloc("VERDICT B (juge indépendant sur la V2)", lire(s("u-buts2_03-verdict-buts.md"))))
juge = lire(os.path.join(ici, "..", "contrat", "consignes", "04-juger-a.md"))
juge += ("\nRègles en plus : (1) l'utilisateur a tranché Q13 en faveur d'un emplacement de sommaire prévu hors des "
         "fichiers de but, rempli plus tard ; ce choix n'est pas à rejuger. (2) Aucune ligne ne doit porter FINALE. "
         "(3) Les éléments qui résument l'atelier doivent être fidèles à la source ATELIER : un élément qui dit "
         "ce que la source ne dit pas est à CORRIGER.")
corps = {"01-reviser.md": lire(os.path.join(ici, "consignes", "01-reviser.md")) + commun + reviseur,
         "02-juger-a.md": juge + commun,
         "03-juger-b.md": juge + commun}
os.makedirs(os.path.join(ici, "briefs"), exist_ok=True)
for nom, texte in corps.items():
    with open(os.path.join(ici, "briefs", nom), "w", encoding="utf-8") as f:
        f.write(texte + "\n")
    print("brief :", nom)
