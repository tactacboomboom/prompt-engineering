# Contrat de la séance AT (2026-12-11)

> Préparé le 2026-12-11 sur le laptop, branche `flix-bus`. Le « go » reste à donner. Modèle : `seances/G-decomposer-une-conversation/contrat-G.md`.

## Objectif
Décomposer une conversation claude.ai en N1 à N4, pour que l'utilisateur puisse ensuite poser des questions dessus.

## Format de sortie
- `V/1 - CONVERSATIONS/$S/` : `raw.md`, `N1.md` à `N4.md`. Format de chaque fichier : `~/.claude/skills/n1n4/process.md`.
- N1 a une section `## Auteurs incertains` (ou « aucun »). Chaque citation de N1 porte sa ligne `L<n>` dans `raw.md`. Tout ce qui vient de l'IA et non de la source porte `[déduit]`.
- `V/2 - CONCEPTS/` et `V/REF/tags.md` : candidats proposés, écrits seulement après accord (D3), même si `process.md` autorise l'ajout direct.
- `bilan-AT.md`, dans ce dossier : critères de fin, sans contenu privé.

`V` = `G:\Mon Drive\10 - Claude\TRANSVERS\flix-bus-vault\`. `$S` est choisi après la lecture et jamais écrit dans ce dépôt, pas plus que le nom du fichier source ni le sujet.

## Outils et sources
Existence vérifiée le 2026-12-11 :
- Le seul fichier de `V/0 - INBOX/` : 87 913 octets, 611 lignes, 14 433 mots.
- `~/.claude/skills/n1n4/process.md`, lecture seule ; `vault/` s'y lit `V`.
- `V/REF/arc.md`, `sidrat.md`, `tags.md` (version du 26/11, fusion au retour sans écraser). `V/2 - CONCEPTS/` est vide : les concepts existants sont sur le PC fixe.

## Périmètre
- On touche : le nouveau dossier de conversation, l'INBOX (vidée après `cmp`), les concepts et tags acceptés, ce dossier de séance. À la clôture : kernel suivant, ledger, `findings.md`.
- On ne touche pas : le reste du Drive, `CLAUDE.md`, le skill, les autres projets. Ni commit ni push sans demande.
- Hors séance : les questions de l'utilisateur sur la conversation viennent après N1 à N4 ; les artifacts éventuels ne sont pas lus sans demande.

## Critères de fin
`D="V/1 - CONVERSATIONS/$S"`.
1. `cmp` de l'original avec `raw.md` réussit avant de vider l'INBOX.
2. `test -s` réussit pour `raw.md` et `N1.md` à `N4.md` dans `$D`.
3. `ls -A "V/0 - INBOX"` ne montre rien.
4. Chaque citation de N1 marquée `L<n>` se trouve à la ligne n de `raw.md` (script dans le scratchpad) : 0 écart.
5. `grep -rF` de `$S` et du nom du fichier source dans ce dépôt ne trouve rien.
6. Accord de l'utilisateur sur N1, puis avant concepts et tags : notés dans `bilan-AT.md`.

## Plan
1. « go » de l'utilisateur, après l'annonce du coût.
2. Copier en `raw.md`, `cmp`, vider l'INBOX.
3. Lire la source en entier, écrire N1, lancer le critère 4. Point d'arrêt : accord sur N1.
4. Écrire N2, N3, N4.
5. Proposer concepts et tags. Point d'arrêt : accord. Écrire.
6. Critères 1 à 6, bilan, clôture.

Coût annoncé, estimation grossière : 60 à 90 k tokens (lecture de la source environ 30 k, écriture de N1 à N4 environ 15 k, relectures et contrôles le reste). Aucun agent : N1 a besoin du texte exact. Seuil de clôture : 70 % de contexte, lu sur la status bar.

## Parallèle
Aucun : une seule instance écrit.
