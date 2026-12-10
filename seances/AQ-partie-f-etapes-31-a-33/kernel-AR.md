--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AQ close (68 % de contexte, 2,89 $, agents -p 0 $). Type : Exécution. Partie F du SaaS v1 finie (étapes 31 à 33) sur le projet « livre PDF en livre audio », dossier `projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`, branche `sprint/S-01` (dernier commit `83fe3bc`). T-001-1 « en cours » dans `etat.json` ; équipe dans `contrats/T-001-1/equipe.yml` (producteur Software Engineer, juge Compliance Engineer, script QA Engineer / SDET) ; pool de 54 rôles dans `roles/pool.md`. Détail : `seances/AQ-partie-f-etapes-31-a-33/`.

[Décisions]
D1 : mandat actif : Claude tranche les décisions humaines (jamais un agent -p), sauf celles dont seul l'utilisateur a la réponse ; chaque cas va dans `registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : contrôle = scripts + 2 juges de modèles différents ; arrêt dès qu'aucun défaut n'est vu par les deux. — Raison : choix de l'utilisateur.
D3 : le pool de rôles fait foi depuis la page de l'utilisateur (54 rôles), pas le plan (52). — Raison : sa source.

[Contraintes]
C1 : un commit par étape (« Etape: <n> », « Parent: <id> ») ; contrôles enchaînés par « && » : `tests/verrous/rejouer.py`, `scripts/lineage.py`, `backlog.py`, `check_ticket.py`, `dor.py --porte --verifier`, `velocite.py --verifier`, `planning.py S-01`, `decoupe.py S-01`, `daily.py --verifier S-01`, `go.py --verifier S-01`, `equipe.py --verifier` (`python -X utf8`) ; ajouts aux registres en CRLF, par Python ; clone neuf avant « sur GitHub ».
C2 : présentation : un schéma simple, mots en clair, règles écrites en clair, une seule question par message, action dans un encadré de 3 mots.

[Action]
Faire passer T-001-1 par les étapes 34 à 36 (partie G, lignes 450 à 488 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`) sur `sprint/S-01`, un commit par étape.
Fait quand : le bouton 36 est franchi à la lettre ou contourné, et les commits sont sur GitHub.

[Ouvert]
Q1 : budget du sprint : 0,02 $ restants ; à relever par l'utilisateur avant tout agent -p (étape 36).
Q2 : 33 points pour 12 de capacité : la date du 16/12 ne tiendra pas ; arrêt prévu au 20/12.
Q3 : la CI ne tourne pas (`ci/` n'est pas `.github/workflows/`).
Q4 : lecture du plan des 9 tickets du jour (bouton 30) toujours non confirmée ; heuristiques de séance non évaluées.
---
