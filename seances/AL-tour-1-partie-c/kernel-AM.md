--- KERNEL /goedel · 2026-12-09 · Prompt Engineering ---

[Contexte]
Séance AL close (104 % de contexte ; agents `-p` 3,13 $). Type : Exécution. Tour 1 du SaaS v1, partie C (étapes 11 à 18) faite sur le projet « livre PDF en livre audio », dans `seances/AJ-tour-1-etapes-1-a-8/projet/` (sans git). 11 et 16 franchis à la lettre ; 12 à 15 faits avec les gabarits `references/doc-template-*` (chaîne v2) ; 17 et 18 contournés. Liste des étapes qui coincent et `comprendre-C.md` dans `seances/AL-tour-1-partie-c/`.

[Décisions]
D1 : mandat de l'utilisateur, prolongé à l'étape 18 (« Je te mandate le choix du tranchage ») : Claude tranche les décisions humaines lui-même (jamais un agent `-p`) et note chaque cas dans `projet/registres/fuites.jsonl`. — Raison : tour 1 = tester le squelette.
D2 : pas d'horizon v2 avant la partie J (étape 48) ; les écarts (95 % lu, mesure sur tout le livre) attendent au registre des fuites. — Raison : choix de l'utilisateur, sinon toute la chaîne devient périmée.
D3 : l'horizon est 2e parent du BRD et du PRD. — Raison : le gabarit MRD n'a aucune case pour les exigences produit.

[Contraintes]
C1 : avant d'écrire un résultat, lancer `python -X utf8 tests/verrous/rejouer.py` puis `python -X utf8 scripts/lineage.py` (depuis `projet/`) ; chaque étape suit les gabarits et les tool-templates que son « But » nomme (lister ces fichiers avant de produire).
C2 : l'utilisateur ne lit pas les paragraphes : réponses courtes, une image pour enfant de 5 ans, puis un encadré d'action.

[Action]
Faire passer le projet par la partie D du SaaS v1 (Product Backlog, étapes 19 à 27 de `seances/AG-ossature-du-systeme/2026-12-08-AG-ossature-v2.md`), dans `projet/`, en notant les étapes qui coincent.
Fait quand : le bouton 27 est franchi à la lettre ou contourné, la liste datée existe et `comprendre-D.md` est écrit.

[Ouvert]
Q1 : les 18 corrections de l'étape 18 (`projet/registres/decisions-chaine.md`) ne sont pas appliquées.
Q2 : la jointure horizon ↔ MRD reste à réparer dans l'ossature ; les docs sont « illisibles » pour un humain (présentation à inventer).
Q3 : ledger AL : 104 % (KR-MISS), violations non évaluées.
---
