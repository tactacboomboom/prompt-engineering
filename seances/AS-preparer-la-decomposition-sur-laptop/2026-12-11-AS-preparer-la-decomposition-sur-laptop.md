# Séance AS — préparer une décomposition sur le laptop (branche `flix-bus`)
Close à 49 % de contexte (97 k) · 1,82 $ · 1 h 12 · aucun agent · heuristiques non évaluées.

Séance hors plan : le kernel AS écrit en AR (étapes 37 à 39 du projet livre audio, `seances/AR-partie-g-etapes-34-a-36/kernel-AS.md`) n'a pas été exécuté et reste valable. La suite de cette séance-ci est dans `kernel-AT.md`.

## Demande
Décomposer une conversation depuis le laptop, en déplacement, sans accès au disque du PC fixe ; puis commit et push sur `flix-bus`.

## Fait
- Constat : le vault `PROMPT ENGINEERING/` n'est ni sur GitHub (ignoré par git, dépôt public) ni sur le Drive. Sur le laptop il ne contient que `.obsidian/`. Les décompositions passées, les concepts et les sources d'artifacts ne sont que sur le PC fixe.
- Décision : la décomposition se fait dans un vault provisoire privé sur le Drive, `G:\Mon Drive\10 - Claude\TRANSVERS\flix-bus-vault\` (`0 - INBOX`, `1 - CONVERSATIONS`, `2 - CONCEPTS`, `REF`), à recopier dans le vault du PC fixe au retour. Rien de la décomposition ne va dans ce dépôt.
- `REF/tags.md` retrouvé : l'utilisateur avait vidé l'original par couper-coller le 30/11. L'historique des versions de Drive gardait une version du 26/11, téléchargée par l'utilisateur et déposée dans le vault provisoire (6 614 octets, 48 lignes). C'est l'état du 26/11 : les tags ajoutés depuis dans le vault du PC fixe n'y sont pas.
- Format `n1n4` présent sur le laptop (`~/.claude/skills/n1n4/process.md`).

## Pas fait
- La décomposition : la conversation n'a pas été déposée dans l'INBOX (vide à la clôture). Clôture demandée par l'utilisateur pour repartir d'un contexte neuf.
- Aucun contrat de séance écrit : la séance s'est arrêtée avant le « go ».

## À faire au retour sur le PC fixe
- Copier `flix-bus-vault\1 - CONVERSATIONS\` dans le vault ; fusionner `REF/tags.md` (26/11) avec celui du PC fixe, sans écraser.
- `CLAUDE.local.md` absent du laptop : la ligne du ledger de cette séance a été écrite à la main.
