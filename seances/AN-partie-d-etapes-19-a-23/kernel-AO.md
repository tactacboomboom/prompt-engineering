--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AN close (99 % de contexte, KR-MISS ; agents -p 1,04 $). Type : Exécution. Partie D du SaaS v1, étapes 19 à 23, faite sur le projet « livre PDF en livre audio ». Le projet a maintenant son propre dépôt public `tactacboomboom/projet-livre-audio`, dans le dossier `projet-livre-audio/` à la racine de Prompt Engineering, avec son historique (AJ à AN). Détail : `seances/AN-partie-d-etapes-19-a-23/`.

[Décisions]
D1 : mandat toujours actif : Claude tranche les décisions humaines (jamais un agent -p) et note chaque cas dans `registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : contrôle = scripts + 2 juges de modèles différents ; arrêt dès qu'aucun défaut créé n'est vu par les deux ; défauts vus par un seul juge au registre. — Raison : choix de l'utilisateur.
D3 : un commit par étape dans le dépôt du projet (serrure : « Etape: <n> » et « Parent: <id> ») ; fins de ligne figées (`.gitattributes`). — Raison : les empreintes du linéage.

[Contraintes]
C1 : avant d'écrire un résultat, depuis `projet-livre-audio/` : `tests/verrous/rejouer.py`, `scripts/lineage.py`, `scripts/backlog.py` (avec `python -X utf8`).
C2 : présentation : aucun code ni symbole sans traduction, dire où sont les fichiers, une étape à la fois, résumé en carrés de couleur et tableaux.

[Action]
Faire passer le projet par les étapes 24 à 27 (lignes 314 à 365 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), un commit par étape, en notant les étapes qui coincent.
Fait quand : le bouton 27 est franchi à la lettre ou contourné, et les 4 commits sont sur GitHub.

[Ouvert]
Q1 : date du but (16/12) presque sûrement ratée : le premier code arrive à l'étape 38.
Q2 : budget de 10 $ du but mangé par le coût de la méthode (5,57 $ au registre).
Q3 : 5 défauts de tickets vus par un seul juge (registre) ; « taille vide » contre « taille ≤ 1 jour ».
Q4 : ledger AN : 99 % (KR-MISS), violations non évaluées.
---
