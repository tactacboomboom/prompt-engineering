--- KERNEL /goedel · 2026-12-01 · prompt-engineering ---

[Contexte]
Projet : extraire de conversations privées une méthode qui mécanise une intention humaine, jusqu'à une page HTML. Séance J : contrat rempli. Les 5 conversations ont N1 à N4, 22 concepts, 6 termes ajoutés. Séance K : exploration, préparer l'essai de la décomposition.

[Décisions]
D1 : toute conversation qui utilise un concept figure dans le champ `sources` de sa note, même sans idée nouvelle. Raison : pouvoir compter les conversations par concept.
D2 : les 3 termes mis en attente ont été ajoutés avec leur note. Raison : sans note, ils ne se comptent pas.

[Contraintes]
C1 : vault `PROMPT ENGINEERING/` hors git, repo public : rien de privé dans `seances/`, ni nom de dossier de conversation.
C2 : phrases courtes, une seule question à la fois, pas de commit ni de sous-agent sans accord. Dernier agent : 103 179 tokens.

[Fichiers à charger]
`findings.md`, `seances/A-fixer-l-objectif/but.md`, `seances/J-finir-la-decomposition/bilan-J.md`.

[Action]
Demander à l'utilisateur s'il veut essayer la décomposition avant de relier les conversations et de bâtir la base. `but.md` met hors sujet une étape construite avant l'essai de la précédente.

[Ouvert]
Q1 : « classer » les 5 conversations : les relier entre elles ou les ranger par thème ? Question posée, sans réponse.
Q2 : le compte par concept suit les liens écrits ; des liens peuvent manquer.
Q3 : N1 de la dernière conversation non relu par l'utilisateur ; 3 dernières notes et corrections non contrôlées par un tiers ; doutes de l'agent non traités ; artifacts joints lus en partie.
Q4 : rien commité en J (vérificateur refusé par les permissions), ni push ; `main` avait 5 commits d'avance. À commiter avec accord : fichiers J et K, `findings.md`, ledger. Antérieurs : fichiers de A, D, H, `graph.json`.
---
