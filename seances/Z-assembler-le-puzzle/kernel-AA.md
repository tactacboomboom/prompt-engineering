--- KERNEL · 2026-12-05 · Prompt Engineering ---

[Contexte]
Séance Z : un daily, puis un nouvel horizon. Exploration, sans agents. Horizon en vigueur : `horizon/2026-12-05.md` (100 % des mots de l'utilisateur, commit `d031526`, non poussé). Trace et relevé 🔸 de 8 couches (kernel = le duo, règles, traducteur, intention, lignage, temps et budget, orchestration avec 52 rôles, ? savoir où on en est) : `seances/Z-assembler-le-puzzle/2026-12-05-Z-assembler-le-puzzle.md`.

[Décisions]
D1 : l'horizon du 05/12 remplace la Q1 (A/B) de Y. — Raison : l'utilisateur, « ce n'est pas conserver mon horizon, ou ajouter des phrase dans mon horizon ».
D2 : le prochain micro but passe par l'atelier, pas en direct. — Raison : l'utilisateur, « afin de ne rien contaminer ».

[Contraintes]
C1 : les 8 couches sont un relevé de Claude, donc une hypothèse : elles ne servent pas de résultat au protocole, sinon on contamine.

[Action]
Séance suivante. Le micro but, dans les mots de l'utilisateur : « faire passer notre protocole IA sur cet horizon. Pour cela, on utilisera l'atelier afin de ne rien contaminer. »
1. Recopier ces mots dans `micro/AAAA-MM-JJ.md`, puis les mettre en forme avec `kit/porte.md` (5 oui).
2. Écrire un contrat d'atelier (`outils/atelier/LISEZMOI.md`) dont l'entrée est seulement `horizon/2026-12-05.md`. Annoncer le coût avant de lancer `atelier.py chaine`.
Fait quand : `journal.csv` de la séance d'atelier montre une chaîne lancée sur l'horizon du 05/12, chaque étape étant OK ou ARRÊT avec son motif.

[Ouvert]
Q1 : qu'est-ce qu'une « pièce » ? A = un concept (recommandé), B = un fichier.
Q2 : phrase 3 de la DoD de X (« je démarre seul ») : à constater lundi 2026-12-07.
Q3 : North Star (adoption ou KR-OK), format « preuve + date » dans `kit/`.
Q4 : 3 commits non poussés (Y, horizon, clôture de Z) ; `revue-O.md` modifié hors séance, pas touché.
---
