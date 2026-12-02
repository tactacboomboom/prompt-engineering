# Brief, étape 7 : produire le sommaire d'une conversation

But (de l'utilisateur) : indexer chaque conversation par ses blocs de questions-réponses, un titre par bloc et une transition entre les blocs, pour pouvoir y retrouver un passage plus tard. Interdits : modifier le `raw.md` ; créer tout autre fichier que la note.

Le dossier de ta conversation t'est donné dans le message qui accompagne ce brief. La racine du projet aussi.

## Lis
1. `seances/O-lire-le-protocole/grille-figee.md` (depuis la racine du projet) : le format exact de la note et les 27 questions auxquelles des juges répondront oui ou non. Suis-les toutes.
2. `raw.md` de ton dossier, en entier, avec les numéros de ligne. Rien n'y marque qui parle : déduis-le du texte (questions, consignes, ton).

Rien d'autre : ni les autres fichiers du dossier, ni d'autres dossiers.

## Règles de découpage (décidées par l'utilisateur)
- Un bloc = un ou plusieurs messages consécutifs de l'utilisateur, puis la réponse de l'IA. Un message court (« oui », « ok ») forme un bloc.
- Si l'IA ouvre la conversation : bloc 0, plage IA seule. Si la conversation finit par un message de l'utilisateur sans réponse : dernier bloc, plage `toi` seule.
- Aucune ligne non vide perdue : l'union des plages couvre tout le `raw.md`. Deux plages peuvent partager une ligne.
- Titre : au plus 6 mots, sans verbe conjugué, clair pour l'utilisateur ; il résume le message et la réponse pris ensemble.
- Transition entre chaque paire de blocs consécutifs, au plus deux phrases, forme libre : elle nomme explicitement ce qui, dans le bloc n, amène le bloc n+1, et la nature du lien (suite, objection, retour…). Pas de formule répétée dans plus d'un tiers des transitions.
- Renvoi `(↩ j)` après le titre seulement si le bloc rouvre la question du bloc j ; une simple mention ne compte pas.

## Écris
Un seul fichier : `0-<préfixe>-sommaire.md` dans ton dossier, où `<préfixe>` est celui des fichiers `<préfixe>-N1.md` du dossier (tu peux lister le dossier pour le connaître). Contenu : `# Sommaire`, la ligne `<n> blocs`, la liste au format de la grille. Rien d'autre : ni frontmatter, ni introduction, ni lien vers d'autres notes.

## Interdit
Modifier ou déplacer tout fichier existant ; créer un autre fichier, même temporaire, dans le vault ; toute commande git.

## Réponse finale
Seulement : le nombre de blocs, et les doutes de découpage en une ligne chacun (au plus 5), sans citer le texte.
