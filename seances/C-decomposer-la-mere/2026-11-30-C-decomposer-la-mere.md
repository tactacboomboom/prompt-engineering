--- KERNEL /goedel · 2026-11-30 · prompt-engineering ---

[Contexte]
Projet : exposer sur une page HTML une méthode qui mécanise une intention humaine, issue de conversations privées. Séance B (exécution) : fini pour son contrat (`seances/B-decomposer-la-mere/contrat-B.md`), une conversation autre que la mère décomposée en N1-N4 et 6 concepts. La mère reste à décomposer : séance C.

[Décisions]
D1 : la mère passe après cette conversation ; un bilan face à `seances/A-fixer-l-objectif/but.md` suit chaque décomposition. Raison : choix de l'utilisateur, qui déroge à « la mère d'abord » de `but.md`.
D2 : pièces jointes dans `PROMPT ENGINEERING/3 - SOURCES/`, non décomposées. Raison : un seul exemplaire, liens non ambigus.
D3 : fichiers préfixés (`<préfixe>-N1.md`), skill `/n1n4` intact. Arrêt après N1 pour accord. Raison : liens ambigus sinon.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`. Source : `.gitignore`.
C2 : `cmp` avec `raw.md` avant de vider l'INBOX. Source : `contrat-B.md`.

[Action]
Attendre que l'utilisateur ait déposé la mère dans `PROMPT ENGINEERING/0 - INBOX/`, mesurer sa taille (`wc -c`), puis proposer comment la décomposer avant toute exécution.

[Ouvert]
Q1 : les concepts sont en prose, alors que `but.md` annonce théorèmes, formules, algorithmes. Les réécrire, ou changer le but ?
Q2 : quel est l'essai d'une décomposition ? `but.md` interdit l'étape suivante sans essai.
Q3 : questions de fond du bilan détaillé, dans le vault privé.
Q4 : `but.md` n'a pas été relu en entier par l'utilisateur ; fichiers de A non commités.
Q5 : `CLAUDE.md` et `README.md` disent encore que l'objectif n'est pas fixé.
---
