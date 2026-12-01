--- KERNEL /goedel · 2026-12-01 · prompt-engineering ---

[Contexte]
Projet : extraire de conversations privées une méthode qui mécanise une intention humaine. Séance K : essai de la décomposition abandonné (`bilan-K.md`). Séance L, exécution : décomposer les deux fiches de `3 - SOURCES`.

[Décisions]
D1 : pas de patch de `n1n4`, qui s'utilise tel quel. Raison : l'utilisateur le mettra à jour hors contexte contaminé.
D2 : les deux fiches = une seule conversation, 22 entrées, rien d'écarté ; elles restent intactes dans `3 - SOURCES`. Raison : décision de l'utilisateur.
D3 : ne plus demander à l'utilisateur de juger de mémoire. Raison : conversations de 80 pages.

[Contraintes]
C1 : notes du vault `PROMPT ENGINEERING/` hors git (sauf 4 réglages), repo public : rien de privé dans `seances/`, ni nom de fiche ou de conversation.
C2 : une seule question à la fois, ni commit ni agent sans accord. Status bar avant N2, arrêt à 70 %. Derniers agents : 43 000 à 60 000 tokens chacun.

[Fichiers à charger]
`seances/L-decomposer-les-fiches/contrat-L.md`, `findings.md`, `seances/A-fixer-l-objectif/but.md`, `~/.claude/skills/n1n4/process.md`.

[Action]
Après le « ok » au brief : lire les deux fiches en entier, créer `raw.md`, vérifier les empreintes du contrat, puis écrire N1 (22 entrées).

[Ouvert]
Q1 : après L, voulu par l'utilisateur : relier, nettoyer les notes, SQLite, vue graphique par rubrique (intersection, puis union moins intersection). Puis seulement : le skill de décomposition.
Q2 : annexe des 9 rubriques pour les 5 conversations ?
Q3 : quel juge pour une décomposition ? `but.md` exige un essai avant l'étape suivante.
Q4 : non commités : fichiers de A, D, H, J, lignes H à J du ledger, ratés I et J, `graph.json` ; `main` non poussé.
Q5 : `n1n4` écrit aussi dans `REF/tags.md`, non cité par le contrat L.
---
