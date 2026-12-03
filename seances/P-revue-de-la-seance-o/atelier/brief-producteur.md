# Brief : produire le sommaire d'une conversation

But : indexer la conversation par ses blocs de questions-réponses, un titre par bloc et une transition entre les blocs, pour pouvoir y retrouver un passage plus tard.

Tu travailles seul : personne ne répondra à une question. **Tu es autorisé à créer le fichier de sortie décrit plus bas, sans demander.** C'est le seul fichier que tu as le droit de créer.

## Lis
1. `bac-0/grille.md` : le format exact de la note et les questions auxquelles un juge répondra oui ou non. Suis-les toutes.
2. `bac-0/raw.md`, en entier, avec les numéros de ligne. Rien n'y marque qui parle : déduis-le du texte (questions, consignes, ton). Des lignes comme « Afficher moins » ou « Afficher plus » sont des restes d'interface : elles appartiennent au message qui les entoure.

Rien d'autre.

## Règles de découpage
- Un bloc = un ou plusieurs messages consécutifs de l'utilisateur, puis la réponse de l'IA. Un message court (« oui », « ok ») forme un bloc.
- Si l'IA ouvre la conversation : bloc 0, plage IA seule. Si la conversation finit par un message de l'utilisateur sans réponse : dernier bloc, plage `toi` seule.
- Aucune ligne non vide perdue : l'union des plages couvre tout le `raw.md`. Deux plages peuvent partager une ligne.
- Titre : au plus 6 mots, sans verbe conjugué, clair pour l'utilisateur ; il résume le message et la réponse pris ensemble.
- Transition entre chaque paire de blocs consécutifs, au plus deux phrases, forme libre : elle nomme explicitement ce qui, dans le bloc n, amène le bloc n+1, et la nature du lien (suite, objection, retour…). Pas de formule répétée dans plus d'un tiers des transitions.
- Renvoi `(↩ j)` après le titre seulement si le bloc rouvre la question du bloc j ; une simple mention ne compte pas.

## Écris
Un seul fichier : `bac-1/sommaire.md`. Contenu : `# Sommaire`, la ligne `<n> blocs`, la liste au format de la grille. Rien d'autre : ni frontmatter, ni introduction, ni lien.

## Interdit
Modifier ou supprimer un fichier existant ; créer un autre fichier, même temporaire ; lire ou écrire hors de `bac-0` et `bac-1` ; toute commande git.

## Réponse finale
Seulement : le nombre de blocs, et les doutes de découpage en une ligne chacun (au plus 5), sans citer le texte.
