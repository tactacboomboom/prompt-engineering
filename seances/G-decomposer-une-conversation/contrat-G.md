# Contrat de la séance G (2026-11-30)

> **Exécuté le 2026-11-30**, résultat dans `bilan-G.md`. Le reste de cet encadré date de la préparation. Ce contrat prime sur `contrat-F.md`. Réponses de l'utilisateur : contrôle à l'aveugle, non ; artifacts, pas de lecture en entier (réponse comprise ainsi, à confirmer avec le « go »). Coût annoncé, estimation grossière : 60 à 100 k tokens hors artifacts. Le « go » reste à donner.

## Objectif
Décomposer une conversation, et sa suite sur une autre IA, en N1 à N4, concepts et tags, en mettant l'application de la méthode avant le sujet.

## Format de sortie
- `V/1 - CONVERSATIONS/$S/` : `raw.md`, `$P-N1.md` à `$P-N4.md`. Format de chaque fichier : `~/.claude/skills/n1n4/process.md`.
- N1 a une section `## Auteurs incertains` (ou « aucun ») : qui parle se déduit du style. N1 note la ligne où commence la suite sur l'autre IA, `[déduit]` si rien ne la marque. Tout ce qui vient de l'IA porte `[déduit]`.
- `V/2 - CONCEPTS/` et `V/REF/tags.md` : seulement après accord, même si `process.md` autorise l'ajout direct.
- `bilan-G.md`, dans le dossier de la séance : critères de fin, puis bilan face à `but.md`, sans contenu privé.

`V` = `PROMPT ENGINEERING/`. `$S` (dossier) et `$P` (nom court) sont choisis après la lecture et jamais écrits hors du vault, pas plus que le nom du fichier source.

## Outils et sources
Existence vérifiée le 2026-11-30 :
- Le seul fichier de `V/0 - INBOX/` : 59 735 octets, 631 lignes, 24 titres. Aucune mention d'une autre IA connue trouvée par recherche de noms.
- `V/SOURCES/` : 27 fichiers, 7 dossiers d'artifacts. Trois versions, revérifiées par empreinte en G (1, 2, 3, 6 ; 4, 7 ; 5). Cinq `.md` (53 Ko), une image. Lire, ne pas exécuter, ne pas déplacer.
- `~/.claude/skills/n1n4/process.md` (4 620 octets), lecture seule ; `vault/` s'y lit `PROMPT ENGINEERING/`.
- `V/REF/arc.md`, `sidrat.md`, `tags.md` ; `V/2 - CONCEPTS/` (14 notes).
- `seances/A-fixer-l-objectif/but.md`, `findings.md`.

## Périmètre
- On touche : le nouveau dossier de conversation, l'INBOX (vidée après `cmp`), les concepts et tags acceptés, `bilan-G.md`, ce contrat. À la clôture : le kernel suivant, le ledger, `findings.md`.
- On ne touche pas : les autres conversations, `V/SOURCES/`, `V/3 - SOURCES/`, `but.md`, `CLAUDE.md`, `README.md`, le skill, les autres projets. Ni commit ni push sans demande.
- Hors séance : questions d'essai, base requêtable, agents d'essai, séance suivante.

## Environnement
Racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin`, 4 commits non poussés. Vault ignoré par git, sauf quatre réglages `.obsidian/`.

## Critères de fin
Définir d'abord `S` et `P`. `D="PROMPT ENGINEERING/1 - CONVERSATIONS/$S"`.
1. `cmp` de l'original avec sa copie réussit avant de vider l'INBOX ; résultat écrit dans `bilan-G.md`.
2. `test -s` réussit pour `"$D/raw.md"` et `"$D/$P-N1.md"` à `"$D/$P-N4.md"`.
3. `ls -A "PROMPT ENGINEERING/0 - INBOX"` ne montre rien.
4. `grep -q "déduit"` réussit sur chacun des quatre fichiers N ; `grep -q "## Auteurs incertains" "$D/$P-N1.md"` aussi.
5. Chaque citation de N1 marquée `L<n>` se trouve à la ligne n de `raw.md` (script hors du projet) : 0 écart.
6. `git ls-files "PROMPT ENGINEERING"` ne montre que `.obsidian/`, et `grep -rF` de `$S` dans `seances/` ne trouve rien.
7. Accords de l'utilisateur après N1, puis avant concepts et tags : notés dans `bilan-G.md`.
8. `bilan-G.md` contient un verdict par critère « Réussi si » de `but.md`.

## Plan
1. « go » de l'utilisateur, après l'annonce du coût.
2. Copier en `raw.md` sous un nom provisoire de dossier si `$S` n'est pas encore choisi, `cmp`, vider l'INBOX.
3. Lire la source par blocs, écrire N1, relire ses nombres et son sens, lancer le critère 5. Point d'arrêt : accord.
4. Demander la status bar. Écrire N2, N3, N4.
5. Redemander la status bar. Proposer concepts et tags. Point d'arrêt : accord. Écrire.
6. Critères 1 à 8, bilan, clôture.

Seuil de clôture : 60 % de contexte (proposé, non mesuré). Artifacts : lecture par recherche, pas en entier, sauf réponse contraire de l'utilisateur.
Dérogation au prompt d'ouverture : la source (plus de 30 Ko) n'est pas confiée à un agent, car N1 a besoin du texte exact.

## Parallèle
Aucun : une seule instance écrit.
