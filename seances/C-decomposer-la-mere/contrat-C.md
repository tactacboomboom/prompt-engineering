# Contrat de la séance C (2026-11-30)

## Objectif
Décomposer la conversation mère, désignée par l'utilisateur, avec `/n1n4`, dans le vault privé, puis faire le bilan face à `but.md`.

## Format de sortie
- `V/1 - CONVERSATIONS/$S/` : `raw.md`, `$P-N1.md` à `$P-N4.md`. `V` = `PROMPT ENGINEERING/` ; `$S` (dossier) et `$P` (préfixe) sont choisis par l'exécutant, différents de ceux de B, et jamais écrits hors du vault.
- `V/2 - CONCEPTS/<concept>.md` pour chaque concept réutilisable, en prose comme en B. `sources:` cite `$P-N4`, et une ligne `statut:` vaut affirmée, appliquée ou constatée. Un concept déjà présent est enrichi : `$P-N4` est ajouté à ses sources.
- Dans N1 à N4, ce qui est déduit par l'IA est marqué `[déduit]` ; le reste vient de la conversation.
- `seances/C-decomposer-la-mere/bilan-C.md` : un verdict par critère « Réussi si » de `but.md`, puis objectif, méthode et hors sujet, sans contenu privé.

## Outils et sources
Existence vérifiée le 2026-11-30, à 15:30 :
- `V/0 - INBOX/` : un seul fichier `.md`, 88 423 octets, 639 sauts de ligne, aucun titre. Aucun paragraphe de plus de 40 caractères en commun avec `raw.md` de B.
- Deux pièces jointes liées par la conversation (43 708 et 12 886 octets), dans `V/3 - SOURCES/`. Non décomposées.
- `V/REF/arc.md`, `V/REF/sidrat.md`, `V/REF/tags.md`
- `~/.claude/skills/n1n4/process.md` (lire `V/` partout où il dit `vault/`)
- `seances/A-fixer-l-objectif/but.md`, `findings.md`

## Périmètre
- On touche : `V/0 - INBOX/`, `V/1 - CONVERSATIONS/$S/`, `V/2 - CONCEPTS/`, `V/REF/tags.md` (ajouts seulement), `bilan-C.md`, ce contrat.
- À la clôture : le kernel, le ledger, `findings.md`.
- On ne touche pas : le skill, `V/3 - SOURCES/`, le dossier de la conversation B, `but.md`, `CLAUDE.md`, `README.md`, les autres projets. Ni commit ni push sans demande.
- Écarts au skill, pour ce projet seulement : noms préfixés `$P-` et liens adaptés ; `source:` accepte toute provenance ; l'INBOX n'est vidée qu'après `cmp` identique avec `raw.md`.

## Environnement
Racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin`. Vault ignoré par git, sauf les réglages Obsidian.

## Critères de fin
Définir d'abord `S` et `P` dans le shell, sans les écrire dans un fichier publié.
1. `for n in raw "$P-N1" "$P-N2" "$P-N3" "$P-N4"; do test -s "PROMPT ENGINEERING/1 - CONVERSATIONS/$S/$n.md" || echo "manque $n"; done` n'affiche rien.
2. `cmp` entre le fichier de l'INBOX et `raw.md` a réussi avant toute suppression ; `wc -c` de `raw.md` vaut 88423.
3. `grep -rl -- "$P-N4" "PROMPT ENGINEERING/2 - CONCEPTS"` affiche au moins un fichier.
4. `grep -rLE '^statut: (affirmée|appliquée|constatée)$' "PROMPT ENGINEERING/2 - CONCEPTS"` n'affiche rien.
5. `grep -rLE 'N4' "PROMPT ENGINEERING/2 - CONCEPTS"` n'affiche rien (chaque concept cite une source).
6. `git ls-files "PROMPT ENGINEERING"` ne montre que `.obsidian/`.
7. `test -s seances/C-decomposer-la-mere/bilan-C.md` réussit.
8. L'essai de la décomposition choisi par l'utilisateur (Q2 du kernel) a un résultat, ou « non fait », écrit dans `bilan-C.md`.

## Plan
1. Copier en `raw.md`, contrôler par `cmp`. L'INBOX n'est pas vidée avant la fin de l'étape 4.
2. Lire `raw.md` en entier, en 4 blocs (lignes 1-160, 161-320, 321-480, 481-640), un seul lecteur : couper entre plusieurs agents ferait perdre les renvois d'un bloc à l'autre. Après chaque bloc, noter ses thèses dans `$P-N1.md` avec les numéros de lignes. Coût estimé : environ 30 000 tokens de lecture (estimé, non mesuré).
3. Fondre les quatre blocs en un N1 et le montrer à l'utilisateur : point d'arrêt, accord avant la suite.
4. Écrire N2, N3, N4, les concepts, les ajouts à `tags.md`.
5. Faire l'essai, lancer les critères, écrire le bilan, clôturer.
Pièces jointes : lire seulement les passages dont la conversation dépend (recherche par mots, puis extraits). Seuil de clôture : 60 % de contexte (proposé, non mesuré) ; s'il est atteint avant l'étape 4, clôturer après N1.
Dérogation au prompt d'ouverture : la lecture de plus de 30 Ko n'est pas confiée à un agent, car la décomposition a besoin du texte.
Agents : aucun. Contrôle à l’aveugle de ce contrat : sauté (pas d’accord donné). Essai : 5 questions écrites par l’utilisateur avant N1, gardées hors du projet jusqu’à la fin de N4 ; réussi à 4 sur 5. Début : 15:47 (heure donnée par l’utilisateur).

## Parallèle
Aucun : une seule instance écrit.
