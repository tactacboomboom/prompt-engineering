--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AO close (38 % de contexte, 6,42 $ + agents -p 1,35 $). Type : Exécution. Partie D du SaaS v1 finie (étapes 19 à 27) sur le projet « livre PDF en livre audio », dossier `projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio` (dernier commit `479a04b`). Product Backlog dans `backlog/` : 14 tickets ready, ordre dans `ordre.md`. Livre test : Guide Scrum 2020 en français, copie à signets gardée hors du dépôt. Détail : `seances/AO-partie-d-etapes-24-a-27/`.

[Décisions]
D1 : mandat actif : Claude tranche les décisions humaines (jamais un agent -p), sauf celles dont seul l'utilisateur a la réponse ; chaque cas va dans `registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : contrôle = scripts + 2 juges de modèles différents ; arrêt dès qu'aucun défaut créé n'est vu par les deux. — Raison : choix de l'utilisateur.
D3 : un commit par étape (« Etape: <n> », « Parent: <id> ») ; contrôles enchaînés par « && », jamais « ; ». — Raison : commit de l'étape 26 fait sur un contrôle rouge.

[Contraintes]
C1 : avant d'écrire un résultat, depuis `projet-livre-audio/` : `tests/verrous/rejouer.py`, `scripts/lineage.py`, `scripts/backlog.py`, `scripts/check_ticket.py`, `scripts/dor.py --porte --verifier` (avec `python -X utf8`) ; vérifier sur un clone neuf avant d'annoncer « sur GitHub ».
C2 : présentation : aucun code ni symbole sans traduction, dire où sont les fichiers, une étape à la fois, carrés de couleur et tableaux, action dans un encadré de 3 mots.

[Action]
Faire passer le projet par les étapes 28 à 30 (partie E, lignes 366 à 405 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), un commit par étape, en notant les étapes qui coincent.
Fait quand : le bouton 30 est franchi à la lettre ou contourné, et les commits sont sur GitHub.

[Ouvert]
Q1 : l'étape 27 a fixé la capacité (12 points, `scrum/capacite.md`) ; l'étape 28 la veut dans `sprints/S-01/capacite.json` et, au sprint 1, une charge d'essai de 3 petits tickets au plus.
Q2 : 33 points pour 12 de capacité : la date du 16/12 ne tiendra pas.
Q3 : `ci/tickets.yml` ne tourne pas (`ci/` n'est pas `.github/workflows/`).
Q4 : ledger AO : heuristiques non évaluées (fichier du vault introuvable).
---
