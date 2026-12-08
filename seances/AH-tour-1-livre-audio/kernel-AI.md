--- KERNEL /goedel · 2026-12-08 · Prompt Engineering ---

[Contexte]
Séance AH close (17 min, 41 % de contexte, 0,83 $). Tour 1 du SaaS v1 (maquette sans IA, 48 étapes, `site/saas/ossature.json`) préparé, pas lancé. Projet du tour 1 : « transformer n'importe quel livre en livre audio », limité à un livre dont la licence permet l'utilisation comme on veut. But du tour : « tester si le squelette porte le sens ». Type : Exécution.

[Décisions]
D1 : l'utilisateur a tranché 5 freins (écouter pour soi, PDF texte + voix française, lecture intégrale, garder le texte de l'auteur sans les marges haut et bas, lui seul juge). — Raison : ses réponses, mot pour mot dans `seances/AH-tour-1-livre-audio/freins-attendus.md`.
D2 : ce fichier sert de grille cachée pour l'étape 4. — Raison : Claude a lu la conversation source, donc il est contaminé.

[Contraintes]
C1 : la matrice des sens (étape 4) est produite par 2 agents neufs de 2 modèles différents, qui ne voient ni `freins-attendus.md` ni la conversation source. Agents et coût à faire valider avant de lancer.
C2 : pas de vrai dépôt pour le projet : on simule dans `seances/AH-tour-1-livre-audio/projet/` et on note l'écart.

[Action]
Réfléchir avec l'utilisateur à la matrice des sens, puis faire passer le projet dans les étapes 1 à 8 du SaaS v1, en notant chaque étape qui coince dans `freins-attendus.md`.
Fait quand : l'étape 8 est franchie et la liste datée des étapes qui coincent existe.

[Ouvert]
Q1 : « FDP » veut-il dire PDF ? (non confirmé)
Q2 : point 4 : garder ou non les notes de bas de page, les titres de chapitres, les tableaux ?
Q3 : ledger AH : violations non évaluées (pas de passe heuristiques).
---
