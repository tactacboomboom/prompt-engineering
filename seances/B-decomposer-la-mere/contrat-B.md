# Contrat de la séance B (2026-11-30)

## Objectif
Décomposer la conversation déposée par l'utilisateur (il a précisé le 30/11 que ce n'est pas la mère) avec `/n1n4`, dans le vault privé, puis faire le bilan face à `but.md`.

## Format de sortie
- `V/1 - CONVERSATIONS/$S/` : `raw.md`, `$P-N1.md` à `$P-N4.md`. `V` = `PROMPT ENGINEERING/` ; `$S` (dossier) et `$P` (préfixe) ne sont pas publiés.
- `V/2 - CONCEPTS/<concept>.md` pour chaque concept réutilisable. `sources:` pointe vers `$P-N4`, et une ligne `statut:` vaut affirmée, appliquée ou constatée.
- `seances/B-decomposer-la-mere/bilan-B.md` : un verdict par critère « Réussi si » de `but.md`, sans contenu privé.

## Outils et sources
Existence vérifiée le 2026-11-30 :
- `V/0 - INBOX/` : un seul fichier `.md`, 30 063 octets, 149 lignes.
- Deux pièces jointes liées par ce fichier (43 708 et 12 886 octets), à la racine de `V` à l'ouverture, déplacées dans `V/3 - SOURCES/` en fin de séance avec l'accord de l'utilisateur
- `V/REF/arc.md`, `V/REF/sidrat.md`, `V/REF/tags.md`
- `~/.claude/skills/n1n4/process.md` (lire `V/` partout où il dit `vault/`)
- `seances/A-fixer-l-objectif/but.md`, `findings.md`

## Périmètre
- On touche : `V/0 - INBOX/`, `V/1 - CONVERSATIONS/`, `V/2 - CONCEPTS/`, `V/REF/tags.md` (ajouts seulement), `bilan-B.md`, ce contrat.
- À la clôture : le kernel, le ledger, `findings.md`.
- On ne touche pas : le skill, le contenu des deux pièces jointes (déplacées, jamais copiées : une copie rendrait leurs liens ambigus), `but.md`, `CLAUDE.md`, `README.md`, les autres projets. Ni commit ni push.
- Écarts au skill, pour ce projet seulement : noms préfixés `$P-` et liens adaptés ; `source:` accepte toute provenance ; l'INBOX n'est vidée qu'après `cmp` identique avec `raw.md`.

## Environnement
Racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin`. Vault ignoré par git, sauf les réglages Obsidian.

## Critères de fin
1. `for n in raw $P-N1 $P-N2 $P-N3 $P-N4; do test -s "PROMPT ENGINEERING/1 - CONVERSATIONS/$S/$n.md" || echo "manque $n"; done` n'affiche rien.
2. `cmp` entre le fichier de l'INBOX et `raw.md` a réussi avant toute suppression.
3. `grep -rL "$P-N4" "PROMPT ENGINEERING/2 - CONCEPTS"` n'affiche rien.
4. `grep -rLE '^statut: (affirmée|appliquée|constatée)$' "PROMPT ENGINEERING/2 - CONCEPTS"` n'affiche rien.
5. `git ls-files "PROMPT ENGINEERING"` ne montre que `.obsidian/`.
6. `test -s seances/B-decomposer-la-mere/bilan-B.md`

## Plan
1. Lire la conversation entière, en une fois. Copier les fichiers, contrôler par `cmp`.
2. Écrire N1, puis le montrer à l'utilisateur : point d'arrêt, accord avant la suite.
3. Écrire N2, N3, N4, les concepts, les ajouts à `tags.md`.
4. Lancer les critères, écrire le bilan, clôturer.
Les pièces jointes : lire seulement les passages dont la conversation dépend (recherche par mots, puis extraits). Aucun agent. Contrôle à l'aveugle du contrat : sauté. Seuil de clôture : 60 % de contexte (proposé, non mesuré).

Modifié pendant la séance : objet, noms et pièces jointes (déplacement accordé par l'utilisateur).

## Parallèle
Aucun : une seule instance écrit.
