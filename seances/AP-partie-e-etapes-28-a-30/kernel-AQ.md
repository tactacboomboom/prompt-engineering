--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AP close (74 % de contexte, 3,72 $ + agents -p 0,76 $). Type : Exécution. Partie E du SaaS v1 finie (étapes 28 à 30) sur le projet « livre PDF en livre audio », dossier `projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`, branche `sprint/S-01` (dernier commit `e8bd950`, tag `S-01-debut`). Sprint 1 : du 11 au 16/12, 3 tickets (T-001, T-002, T-003, 6 points sur 12), 9 tickets du jour dans `tickets/`. Budget du projet : 6,72 $ sur 10 $. Détail : `seances/AP-partie-e-etapes-28-a-30/`.

[Décisions]
D1 : mandat actif : Claude tranche les décisions humaines (jamais un agent -p), sauf celles dont seul l'utilisateur a la réponse ; chaque cas va dans `registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : contrôle = scripts + 2 juges de modèles différents ; arrêt dès qu'aucun défaut n'est vu par les deux. — Raison : choix de l'utilisateur.
D3 : `outil/cli.py` partagé par 3 tickets du jour, l'un après l'autre, déclaré (« partage: ») et tracé. — Raison : décision de l'utilisateur.

[Contraintes]
C1 : un commit par étape (« Etape: <n> », « Parent: <id> ») ; contrôles enchaînés par « && » : `tests/verrous/rejouer.py`, `scripts/lineage.py`, `backlog.py`, `check_ticket.py`, `dor.py --porte --verifier`, `velocite.py --verifier`, `planning.py S-01`, `decoupe.py S-01` (`python -X utf8`) ; clone neuf avant « sur GitHub ».
C2 : présentation : un schéma simple, mots en clair, une seule question par message, action dans un encadré de 3 mots.

[Action]
Faire passer le projet par les étapes 31 à 33 (partie F, lignes 409 à 449 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`) sur la branche `sprint/S-01`, un commit par étape.
Fait quand : le bouton 33 est franchi à la lettre ou contourné, et les commits sont sur GitHub.

[Ouvert]
Q1 : l'utilisateur n'a pas confirmé avoir lu le plan des 9 tickets du jour (bouton 30).
Q2 : 33 points pour 12 de capacité : la date du 16/12 ne tiendra pas ; arrêt prévu au 20/12.
Q3 : la CI ne tourne pas (`ci/` n'est pas `.github/workflows/`).
Q4 : clôture AP à 74 % (au-dessus du seuil de 70 %) ; heuristiques non évaluées (fichier du vault introuvable).
---
