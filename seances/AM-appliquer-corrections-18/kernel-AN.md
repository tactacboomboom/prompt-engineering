--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AM close (71 % de contexte ; agents `-p` 0,66 $). Type : Exécution. Les 18 corrections de l'étape 18 sont appliquées à la chaîne MRD → BRD → PRD → SRD du projet « livre PDF en livre audio » (`seances/AJ-tour-1-etapes-1-a-8/projet/`, sans git propre) : squelette 21/21, 2 juges puis 1 tour de convergence (0 défaut nouveau). Détail : `projet/registres/decisions-chaine.md` (section Application) et `seances/AM-appliquer-corrections-18/`.

[Décisions]
D1 : mandat de l'utilisateur toujours actif : Claude tranche les décisions humaines (jamais un agent `-p`) et note chaque cas dans `projet/registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : boucle de contrôle = 1 script squelette + 2 juges de modèles différents ; un tour de plus ne relit que les lignes changées ; arrêt dès qu'aucun juge ne voit de défaut créé. Défauts vus par un seul juge → registre des fuites. — Raison : choix de l'utilisateur ; un juge trouve toujours quelque chose.
D3 : pas d'horizon v2 avant la partie J (étape 48). — Raison : choix de l'utilisateur.

[Contraintes]
C1 : avant d'écrire un résultat, lancer depuis `projet/` `python -X utf8 tests/verrous/rejouer.py` puis `python -X utf8 scripts/lineage.py` ; ajouter aux registres CRLF avec Python, jamais par heredoc (le sceau casse).
C2 : l'utilisateur ne lit pas les paragraphes : réponses courtes, image pour enfant de 5 ans, encadré d'action ; à la clôture, `comprendre-<partie>.md`.

[Action]
Faire passer le projet par la partie D du SaaS v1, étapes 19 à 23 seulement (rôles et Product Goal, epics, DoD, DoR et gabarit de ticket, tickets), lues dans `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md` (lignes 249 à 313), dans `projet/`, en notant les étapes qui coincent.
Fait quand : le bouton 23 est franchi à la lettre ou contourné, et la liste datée des étapes qui coincent existe.

[Ouvert]
Q1 : O-3 (routine quotidienne) sans parent : les listes Hors V1 n'ont pas d'identifiant — à réparer dans l'ossature.
Q2 : 5 défauts vus par un seul juge au registre (BRD-1, BRD-23, bilan des décisions, code 40, outils de S-21).
Q3 : jointure horizon ↔ MRD et docs illisibles pour un humain (hérités d'AL).
Q4 : ledger AM : 71 % (KR-MISS), violations non évaluées.
---
