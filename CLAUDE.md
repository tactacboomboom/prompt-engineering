# Prompt Engineering
Projet sur la science du prompt engineering. L'objectif n'est pas encore fixé : le demander à l'utilisateur à la séance A, ne pas l'inventer.

Fichiers clés :
- `findings.md` : erreurs passées et faits appris. **À lire avant de planifier un travail.**
- `prompts/` : les prompts du projet
- `seances/` : un dossier par séance
- `data/ops-ledger.csv` : une ligne par séance
- Le dossier qui contient `.obsidian/` : vault de notes de l'utilisateur

## Règles
- Ici, Claude fait le travail du projet : la règle « le master ne code pas » du CLAUDE.md parent ne s'applique pas.
- Commencer par la solution la plus simple. Pas de sous-agent sans accord sur leur nombre **et** leur coût estimé.
- Avant un travail long, annoncer le résultat attendu, le coût et le point d'arrêt. Un travail bloqué s'arrête et s'explique en trois phrases.
- Un exécutant ou un juge ne crée pas de nouvelles exigences : seule la demande de l'utilisateur fait foi.
- Repo public : aucun secret, aucune donnée personnelle, aucun contenu des autres projets. Vérifier `git diff --cached` avant chaque commit, notes du ledger comprises.
- Ne modifier les notes du vault que sur demande.

## Conventions
- Séance : un objectif, dans `seances/<lettre>-<slug>/AAAA-MM-JJ-<lettre>-<slug>.md` (slug en kebab-case).
- Prompt : un concept par fichier, `prompts/NN_<concept>.md`. Les versions vivent dans git, jamais dans le nom (`_v2`, `_final`).
- Ledger : ajouter des lignes, ne jamais modifier l'en-tête.
- Horizon : `horizon/AAAA-MM-JJ.md` = le but de l'utilisateur, 100 % ses mots, rien d'autre. Un fichier par version, figé, jamais modifié ; la date la plus récente fait foi.
- Une leçon apprise va dans `findings.md`. Elle ne devient une règle ici que si l'oublier ferait refaire l'erreur.

## Outils
- Clôture de séance : `/goedel`, puis une ligne au ledger. La commande est dans `CLAUDE.local.md` (propre à la machine, non publié).
