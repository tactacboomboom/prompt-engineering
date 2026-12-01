--- KERNEL /goedel · 2026-12-01 · prompt-engineering ---

[Contexte]
Projet : extraire de conversations privées une méthode qui mécanise une intention humaine. Séance L, finie : les deux fiches de `3 - SOURCES` sont décomposées (`bilan-L.md`), jugées par deux agents, corrigées ensuite. Séance M, exploration : cadrer la mise en relation des notes de `1 - CONVERSATIONS` et `2 - CONCEPTS`.

[Décisions]
D1 : `n1n4` s'utilise tel quel, sans patch ; `REF/tags.md` est complété par lui. Raison : contrat L (critère 1), bilan L.
D2 : les fiches restent intactes dans `3 - SOURCES`. Raison : décision de l'utilisateur.
D3 : ne pas demander à l'utilisateur de juger de mémoire. Raison : conversations de 80 pages.

[Contraintes]
C1 : notes du vault `PROMPT ENGINEERING/` hors git (sauf 4 réglages), repo public : rien de privé dans `seances/`, ni nom de fiche ou de conversation.
C2 : une seule question à la fois, ni commit ni agent sans accord. Arrêt à 70 % (L : 85 %, sans mesure avant). Juge : environ 80 000 tokens.

[Fichiers à charger]
`seances/L-decomposer-les-fiches/bilan-L.md`, `findings.md`, `seances/A-fixer-l-objectif/but.md`.

[Action]
Après le « ok » au brief : demander à l'utilisateur, en une question, ce que « relier » doit produire et à quoi cela servira ; puis écrire le contrat M. Aucune note modifiée avant.

[Ouvert]
Q1 : ordre voulu par l'utilisateur : relier, nettoyer, SQLite, vue graphique par rubrique (intersection, puis union moins intersection), puis seulement le skill.
Q2 : annexe des 9 rubriques pour les 5 autres conversations ?
Q3 : la version corrigée de L n'a été relue par aucun juge. Contenu hors propriétés : recopié, pas analysé.
Q4 : non commités : fichiers de A, D, H, J, lignes H à J et « daily » du ledger, ratés I et J, `graph.json` ; `main` non poussé.
Q5 : `raw.md` a changé seul en séance L (fins de ligne), cause inconnue.
---
