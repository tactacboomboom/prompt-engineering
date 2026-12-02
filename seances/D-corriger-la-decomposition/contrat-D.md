# Contrat de la séance D (2026-11-30)

> **Reporté le 2026-11-30, non exécuté.** But en pause : aucune étape du plan n'a été faite. Contrôle à l'aveugle : sauté. Détail : kernel de la séance E.

## Objectif
Faire garder à la décomposition de la mère ce qui a manqué (personnes et métiers, disciplines, phrases à retenir, messages de l'humain), puis refaire l'essai.

## Format de sortie
Option proposée, à confirmer par l'utilisateur : une étape ajoutée, sans retoucher N1 à N4.
- `V/1 - CONVERSATIONS/$S/$P-N0.md` : un inventaire en quatre sections, `## Personnes et métiers`, `## Disciplines`, `## Phrases à retenir`, `## Messages de l'humain`.
- Dans les trois premières sections, une entrée par ligne : `- L<n> : <extrait copié mot pour mot de la ligne n de raw.md>`. Un commentaire de l'IA va sur une ligne à part, qui commence par `  [déduit]`.
- La section des messages est recopiée de `raw.md` par script, à partir d'intervalles de lignes : `### H<k> (L<a>-L<b>)`, puis le texte exact. `raw.md` ne marque pas qui parle : chaque intervalle est une déduction, à valider par l'utilisateur.
- `bilan-D.md`, dans le dossier de la séance : résultat de l'essai, puis un verdict par critère « Réussi si » de `but.md`, sans contenu privé.

`V` = `PROMPT ENGINEERING/`. `$S` (dossier) et `$P` (préfixe) sont ceux de la mère ; ils ne sont jamais écrits hors du vault.

## Outils et sources
Existence vérifiée le 2026-11-30 :
- `V/1 - CONVERSATIONS/$S/` : `raw.md` (88 423 octets, 639 sauts de ligne), `$P-N1.md` à `$P-N4.md`
- `seances/C-decomposer-la-mere/bilan-C.md` et `contrat-C.md`
- `seances/A-fixer-l-objectif/but.md`, `findings.md`
- `~/.claude/skills/n1n4/process.md` : lecture seule

## Périmètre
- On touche : `$P-N0.md` (nouveau), `bilan-D.md`, ce contrat. À la clôture : le kernel, le ledger, `findings.md`.
- On ne touche pas : N1 à N4, `raw.md`, les concepts, `REF/`, l'autre conversation, `but.md`, `CLAUDE.md`, `README.md`, le skill, les autres projets. Ni commit ni push sans demande.
- Hors séance : Q1, Q3, Q6 du kernel. Q4 (message au hasard) : seulement si `$P-N0.md` est validé et s'il reste du contexte.

## Environnement
Racine du projet `Prompt Engineering`, git oui, branche `main`, remote `origin`. Vault ignoré par git, sauf quatre réglages `.obsidian/`.

## Critères de fin
Définir d'abord `S` et `P` dans le shell. `D="PROMPT ENGINEERING/1 - CONVERSATIONS/$S"`.
1. `test "$(grep -cE '^## (Personnes et métiers|Disciplines|Phrases à retenir|Messages de l.humain)$' "$D/$P-N0.md")" = 4` réussit.
2. Un script Python, gardé hors du projet, vérifie que chaque extrait `- L<n> : …` est contenu dans la ligne n de `raw.md` et que chaque bloc `H<k>` est identique aux lignes citées ; il affiche `0 écart`.
3. `sha256sum` de `raw.md` et de N1 à N4 : identique avant et après la séance.
4. `git ls-files "PROMPT ENGINEERING"` ne montre que `.obsidian/`.
5. L'utilisateur a validé les intervalles des messages : oui ou non, écrit dans `bilan-D.md`.
6. Le résultat de l'essai est écrit dans `bilan-D.md`, ou « non fait ».

## Plan
1. L'utilisateur écrit ses nouvelles questions avant toute lecture et les garde hors du projet. Point d'arrêt.
2. Relever les empreintes `sha256sum`. Demander la status bar.
3. Lire `raw.md` en 4 blocs (lignes 1-160, 161-320, 321-480, 481-640). Après chaque bloc, écrire ses entrées dans `$P-N0.md` avant de lire le suivant. Environ 30 000 tokens de lecture (estimé en C, non mesuré).
4. Montrer à l'utilisateur la liste des intervalles de messages, sans le texte. Point d'arrêt, accord avant la suite.
5. Recopier les messages par script et lancer les critères 1 à 4.
6. Essai : l'utilisateur donne ses questions ; celui qui répond ne lit que N0 à N4 et les concepts, et cite. Le seuil et le répondant sont ceux que l'utilisateur a choisis à l'ouverture.
7. Écrire le bilan, clôturer.

Seuil de clôture : 60 % de contexte (proposé, non mesuré) ; status bar demandée après chaque bloc. S'il est atteint avant l'étape 6, clôturer et faire l'essai en séance E.
Dérogation au prompt d'ouverture : la lecture de plus de 30 Ko n'est pas confiée à un agent, car l'inventaire a besoin du texte exact.

## Parallèle
Aucun : une seule instance écrit.
