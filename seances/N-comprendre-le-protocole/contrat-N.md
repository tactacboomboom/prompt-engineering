# Contrat de la séance N (2026-12-01)

## Objectif
Finir le cadrage de la séance M, puis poursuivre la compréhension du protocole IA (mots du kernel N ; rien de plus n'est décidé).

## Format de sortie
- `seances/M-relier-les-notes/contrat-M.md` : ligne « État » mise à jour avec la réponse de l'utilisateur, et corrections demandées par lui.
- `seances/N-comprendre-le-protocole/bilan-N.md` : en markdown, questions et réponses de l'utilisateur avec ses mots, sans contenu privé ; but « fini », « en pause (où) » ou « abandonné ».
- Le reste se passe dans le chat.

## Outils et sources
- `seances/M-relier-les-notes/contrat-M.md` (2,5 Ko) et `bilan-M.md` (2,6 Ko).
- `seances/A-fixer-l-objectif/but.md` (1,6 Ko), `findings.md` (10 Ko).
- Kernel : `seances/N-comprendre-le-protocole/2026-12-01-N-comprendre-le-protocole.md` (1,9 Ko). Q1 : types des autres conversations et comptage (un concept compte 1 par conversation), proposés par l'IA, à confirmer ou corriger. Q2 : garder ou retirer les critères 2 et 3 du contrat M.
- Clôture : commande du ledger dans `CLAUDE.local.md`.
- Mémoire privée `classement-concepts-m.md`, dans le dossier mémoire de Claude pour ce projet (hors repo) : elle nomme les conversations et celle du protocole (`raw.md`, L545-640, 12 Ko) ; ces noms se montrent dans le chat, pas dans `seances/`.

## Périmètre
- Touché : `contrat-M.md`, `bilan-N.md` ; à la clôture `data/ops-ledger.csv`, `findings.md`, kernel suivant.
- Non touché : le vault `PROMPT ENGINEERING/`, les skills, les autres projets. Aucune construction (horizons, SQLite, skill, contrôle par script). Aucun placement de concept ou de règle sur les étapes sans demande de l'utilisateur.
- Rien de privé dans `seances/` (repo public). Ni commit, ni push, ni agent sans accord (nombre et coût).
- Une question à la fois, sans proposer de formulation d'intention.

## Environnement
Dossier racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin` ; 8 commits non poussés.

## Critères de fin
Proposés par l'IA, sauf 1 (kernel).
1. `contrat-M.md` a été montré en entier ; sa ligne « État » dit « relu, oui » ou cite la correction ou « reporté » : `grep -n "État" seances/M-relier-les-notes/contrat-M.md`.
2. `bilan-N.md` donne la réponse de l'utilisateur à Q1 (types et comptage) et à Q2 (critères 2 et 3 de M), ou « sans réponse ».
3. Pour la compréhension du protocole, `bilan-N.md` liste chaque question que l'utilisateur a posée et dit « répondu, il confirme avoir compris » ou « non ». S'il n'en pose aucune : « aucune posée ».
4. Aucune note du vault n'a changé pendant la séance : `find "PROMPT ENGINEERING" -name "*.md" -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum | sha256sum` (Git Bash) donne `c7292b3c69d4a205`, valeur prise avant le go (hors modification faite par l'utilisateur, à noter).

## Plan
0. Le « go » de l'utilisateur vaut accord sur ce contrat, ses critères et l'écriture de `contrat-M.md` et `bilan-N.md`.
1. Montrer `contrat-M.md` en entier, demander « oui » ou correction (critère 1).
2. Poser Q1, puis Q2, une à la fois (critère 2). Si les critères 2 et 3 de M sont gardés, ils sont reportés, pas faits en N.
3. Répondre aux questions de l'utilisateur sur le protocole, en citant les lignes de `raw.md` dans le chat (critère 3). S'il n'a pas de question, s'arrêter : but « en pause », sauf s'il dit « fini ».
4. Clôture : contrôle 4, `bilan-N.md`, puis `/goedel` et ligne du ledger avec accord. Les modifications déjà non commitées ne sont pas commitées sans accord. Kernel suivant : `seances/O-<slug>/`, slug choisi avec l'utilisateur.
Lecture de plus de 30 Ko : par agent, seulement avec accord sur le nombre et le coût ; sinon lire des extraits. Status bar demandée avant chaque étape longue. Seuil de clôture : 60 % de contexte (proposé, non mesuré ; arrêt au plus tard à 70 %, kernel N).

## Parallèle
Aucun agent n'écrit. Un seul propriétaire de tous les fichiers : la séance N.

## Nouveaux objets (ajoutés en séance N, à la demande de l'utilisateur ; pas à faire maintenant)
- **Blocs Q/R.** Pour chaque conversation : compter les blocs de questions-réponses, puis un schéma BLOC 1 -> BLOC 2 ... -> BLOC n qui montre comment on passe du bloc n au bloc n+1. Ensuite, creuser les conversations pour répondre aux questions sur le protocole. Le point sur le trilemme d'Agrippa est dans l'une d'elles (nom en mémoire privée).
- **Étapes 0 à 3 du protocole** : « à mieux travailler » (utilisateur). Origine : pourquoi l'étape 3 n'est-elle pas l'étape 2 ?
