--- KERNEL /goedel · 2026-12-10 · Prompt Engineering ---

[Contexte]
Séance AR close (94 %, KR-MISS). Exécution. Projet « livre PDF en livre audio », `projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`. Étapes 34-35 faites (35 contournée : contamination par le contexte du compte, git et mémoire), 36 faite côté script. Travail du ticket sur la branche `ticket/T-001-1`, dossier séparé `C:\Users\bensa\wt\livre-audio-T-001-1` (tests dans `tests/T-001-1/test_licence.py`, table dans `contrats/T-001-1/controles.md`) ; outils sur `sprint/S-01`. Détail : `seances/AR-partie-g-etapes-34-a-36/`.

[Décisions]
D1 : mandat actif : Claude tranche les décisions humaines sauf celles dont seul l'utilisateur a la réponse ; chaque cas dans `registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : « Budget infini » : plus de plafond sprint ni ticket ; reste 10 $ du projet (verrou V-budget). — Raison : l'utilisateur.
D3 : contrôle = scripts + 2 juges de modèles différents. — Raison : l'utilisateur.

[Contraintes]
C1 : un commit par étape (« Etape: n », « Parent: T-001-1 ») ; chaîne de contrôles du kernel AR + `scripts/contrat.py --verifier` ; registres en CRLF par Python ; aucune donnée personnelle (dépôt public).
C2 : agents -p : `--permission-mode acceptEdits` ; une question par message, action en encadré de 3 mots.

[Action]
Montrer l'écran de l'étape 36 (`python -X utf8 scripts/controles.py --ecran T-001-1`) et obtenir la validation du sens des 5 tests ; puis étapes 37 à 39 (lignes 489 à 527 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`).
Fait quand : bouton 36 validé par l'utilisateur et le bouton 39 franchi ou contourné, commits sur GitHub.

[Ouvert]
Q1 : contrat du producteur à régénérer pour lire `tests/T-001-1/` (noms d'interface choisis par le testeur).
Q2 : DoD : `dod.py` (dd3, dd4) ne colle pas aux tickets du jour ni au format du juge.
Q3 : retirer la contamination (compte, git, mémoire) des séances -p ; V-lineage rouge (13 anciens fichiers).
Q4 : KR-MISS (94 %) ; heuristiques non évaluées.
---
