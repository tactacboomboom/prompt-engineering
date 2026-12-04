"""Passe 2 : briefs/NN-role.md = consigne + textes sources recopiés tels quels (aucune saisie à la main).

Usage : python generer_briefs.py <demande.md> <horizon.md> <CLAUDE.md projet> <dossier sorties passe 1>
Le réviseur voit la V1 et les deux verdicts ; les juges ne voient pas les verdicts de la passe 1.
"""
import os
import sys

ici = os.path.dirname(os.path.abspath(__file__))
demande, horizon, claude_md, sorties = sys.argv[1:5]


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
          + bloc("TRANCHE (passe 1, sens retenus ou FINALE)", lire(s("u-buts_02-tranche-buts.md"))))
reviseur = (bloc("ARCHITECTURE V1", lire(s("u-buts_03-architecture-buts.md")))
            + bloc("VERDICT A (juge indépendant sur la V1)", lire(s("u-buts_04-verdict-buts.md")))
            + bloc("VERDICT B (juge indépendant sur la V1)", lire(s("u-buts_05-verdict-buts.md"))))
juge = lire(os.path.join(ici, "..", "contrat", "consignes", "04-juger-a.md"))
juge += ("\nRègle en plus : l'architecture ne doit contenir qu'une seule question finale à deux options "
         "(lignes [FINALE Q<n>] d'un seul numéro) ; sinon écris une ligne MANQUE qui le dit.")
corps = {"01-reviser.md": lire(os.path.join(ici, "consignes", "01-reviser.md")) + commun + reviseur,
         "02-juger-a.md": juge + commun,
         "03-juger-b.md": juge + commun}
os.makedirs(os.path.join(ici, "briefs"), exist_ok=True)
for nom, texte in corps.items():
    with open(os.path.join(ici, "briefs", nom), "w", encoding="utf-8") as f:
        f.write(texte + "\n")
    print("brief :", nom)
