--- KERNEL /goedel · 2026-12-05 · Prompt Engineering ---

[Contexte]
Séance AA : protocole IA (10 étapes) passé sur `horizon/2026-12-05.md` dans l'atelier, 4 modèles Claude, 34 lancements, 6,62 $. Livrable : `seances/AA-protocole-sur-horizon/horizon-reecrit.md` (réécriture, pas un horizon gravé), intégrant les 14 réponses de l'utilisateur (`reponses.md`). Prochaine séance : Exploration (daily).

[Décisions]
D1 : « 95 % » = 3 modèles sur 3 + citation d'une autre phrase ; résultat 0/24, donc l'utilisateur a répondu lui-même. — Raison : son seuil, puis « je veux bien y répondre ».
D2 : le sens se mesure par reconstruction à l'aveugle et couverture, pas par les juges. — Raison : juges 12/12 pendant 8 écarts sur 23.
D3 : `horizon/` reste 100 % mots de l'utilisateur ; la réécriture vit dans la séance. — Raison : convention Horizon.

[Contraintes]
C1 : `atelier.py` n'a pas de modèle par étape : `ATELIER_AGENT="claude --model <id>"` + `lancer` étape par étape ; `orchestre.py` injecte les entrées dans les briefs. — Source : séance AA.
C2 : repo public : chemins locaux masqués en `<utilisateur>`. — Source : CLAUDE.md.

[Action]
Daily : l'utilisateur lit `horizon-reecrit.md`, puis dit dans ses mots le micro but suivant (le texte place en premier « dénombrer les pièces du puzzle » ; ne pas le choisir pour lui).
Fait quand : `micro/AAAA-MM-JJ.md` contient ses mots et passe `kit/porte.md` (5 oui).

[Ouvert]
Q1 : versionner chaque tour par un commit, pas par des copies `donnees-tourN/`.
Q2 : l'orchestrateur a lu les sorties des agents (réponse 13 : il ne devrait pas) ; reconstruction à accepter plusieurs lettres ; 3 cas limites ouverts.
Q3 : clôture à 80 % (KR-MISS) ; passe heuristiques non faite.
Q4 : hérité de Z : « je démarre seul » à constater lundi 2026-12-07 ; format de la North Star.
---
