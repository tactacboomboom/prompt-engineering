# Contrat de la séance F (2026-11-30)

> **En pause le 2026-11-30, non exécuté.** Préparation faite, fichier déposé et mesuré, conversation lue seulement par recherche de mots. Contrôle à l'aveugle du contrat : sauté. La source et les artifacts trouvés sont décrits dans le kernel de la séance G, qui prime sur ce contrat : `bilan-F.md` devient `bilan-G.md`, « séance G hors séance » ne vaut plus, dépôt et mesure déjà faits (marques d'auteur à relever), artifacts dans `SOURCES/`.

## Objectif
Décomposer une conversation, et sa suite sur une autre IA, en N1 à N4, concepts et tags, en mettant l'application de la méthode avant le sujet.

## Format de sortie
- `V/1 - CONVERSATIONS/$S/` : `raw.md`, `$P-N1.md` à `$P-N4.md`. Format de chaque fichier : `~/.claude/skills/n1n4/process.md`. La suite sur l'autre IA est dans le même fichier (réponse de l'utilisateur) : N1 note la ligne où elle commence, `[déduit]` si rien ne la marque.
- N1 a une section `## Auteurs incertains` (ou « aucun ») : qui parle se déduit du style. Tout ce qui vient de l'IA porte `[déduit]`.
- `V/2 - CONCEPTS/` et `V/REF/tags.md` : seulement après accord, même si `process.md` autorise l'ajout direct.
- Artifacts (versions d'une app), s'il y en a : `V/3 - SOURCES/`, avec l'accord de l'utilisateur.
- `bilan-F.md`, dans le dossier de la séance : critères de fin, puis bilan face à `but.md`, sans contenu privé.

`V` = `PROMPT ENGINEERING/`. `$S` (dossier) et `$P` (nom court) sont choisis au dépôt et jamais écrits hors du vault.

## Outils et sources
Existence vérifiée le 2026-11-30 :
- `~/.claude/skills/n1n4/process.md` (4 620 octets), lecture seule ; `vault/` s'y lit `PROMPT ENGINEERING/`
- `V/REF/arc.md`, `sidrat.md`, `tags.md` ; `V/2 - CONCEPTS/` (14 notes) ; `V/3 - SOURCES/`
- `seances/A-fixer-l-objectif/but.md`, `findings.md`
- `V/0 - INBOX/` : vide. Un seul fichier source, à déposer par l'utilisateur.

## Périmètre
- On touche : le nouveau dossier de conversation, l'INBOX, les concepts et tags acceptés, `bilan-F.md`, ce contrat. À la clôture : le kernel suivant, le ledger, `findings.md`.
- On ne touche pas : les autres conversations, `but.md`, `CLAUDE.md`, `README.md`, le skill, les autres projets. Ni commit ni push sans demande.
- Hors séance : questions d'essai, base requêtable, agents d'essai, séance G.

## Environnement
Racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin`. Vault ignoré par git, sauf quatre réglages `.obsidian/`.

## Critères de fin
Définir d'abord `S` et `P`. `D="PROMPT ENGINEERING/1 - CONVERSATIONS/$S"`.
1. `cmp` de l'original avec sa copie réussit avant de vider l'INBOX ; résultat écrit dans `bilan-F.md`.
2. `test -s` réussit pour `"$D/raw.md"` et `"$D/$P-N1.md"` à `"$D/$P-N4.md"`.
3. `ls -A "PROMPT ENGINEERING/0 - INBOX"` ne montre rien.
4. `grep -q "déduit"` réussit sur chacun des quatre fichiers N ; `grep -q "## Auteurs incertains" "$D/$P-N1.md"` aussi.
5. Chaque citation de N1 marquée `L<n>` se trouve à la ligne n de sa source (script hors du projet) : 0 écart.
6. `git ls-files "PROMPT ENGINEERING"` ne montre que `.obsidian/`, et `grep -rF` de `$S` dans `seances/` ne trouve rien.
7. Accords de l'utilisateur après N1, puis avant concepts et tags : notés dans `bilan-F.md`.
8. `bilan-F.md` contient un verdict par critère « Réussi si » de `but.md`.

## Plan
1. L'utilisateur dépose le fichier. Mesurer (octets, lignes, marques d'auteur), annoncer le coût. Point d'arrêt : « go ».
2. Copier en `raw.md`, `cmp`, vider l'INBOX.
3. Lire la source par blocs, écrire N1, relire ses nombres et son sens, lancer le critère 5. Point d'arrêt : accord.
4. Demander la status bar, avant N2. Écrire N2, N3, N4.
5. Proposer concepts et tags. Point d'arrêt : accord. Écrire.
6. Critères 1 à 8, bilan, clôture.

Seuil de clôture : 60 % de contexte (proposé, non mesuré). La status bar est lue avant N2 puis avant l'étape 5.
Dérogation au prompt d'ouverture : une lecture de plus de 30 Ko n'est pas confiée à un agent, car N1 a besoin du texte exact.

## Parallèle
Aucun : une seule instance écrit.
