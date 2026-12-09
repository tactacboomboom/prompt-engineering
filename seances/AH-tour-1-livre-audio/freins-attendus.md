# Freins attendus — tour 1 (séance AH, 2026-12-08)

Projet du tour 1, mots de l'utilisateur : « transformer n'importe quel livre en livre audio ».
Limite du tour 1, mots de l'utilisateur : « si pour notre Tour 1 on s'occupe de prendre un livre dont la licence permet l'utilisation comme on veut alors c'est bon. Le reste ça ne m'intéresse pas. »

Source des freins : `PROMPT ENGINEERING/1 - CONVERSATIONS/steppe-livre-audio/` (raw, sommaire, N1 à N4), lue par Claude en séance AH.

**Grille cachée.** Les agents de l'étape 4 (matrice des sens) ne doivent pas voir ce fichier. Un script vérifiera ensuite que leur matrice contient les termes tranchés ci-dessous. Si un terme manque, l'étape 4 coince.

## Freins supprimés par la limite du tour 1
- Droit d'auteur, revente, résumé.
- DRM (livre verrouillé).
- Accord éditeurs, vente de l'outil.

## Freins tranchés par l'utilisateur (ses mots, tels quels)
| # | Frein | Terme de la phrase | Réponse de l'utilisateur |
|---|---|---|---|
| 1 | Que permet la licence ? | « comme on veut » | « écouter pour moi » |
| 2 | Quels livres ? | « n'importe quel livre » | « FDP texte et voix française » |
| 3 | Lecture ou résumé ? | « livre audio » | « lecture intégrale » |
| 4 | Que garder du texte ? | « transformer » | « une truc simple : ce que l'auteur à écrit dans le texte. Les marges haut et bas de pages à supprimer. » |
| 5 | Qui juge le résultat ? | (méthode) | « bah oui c'est moi le juge. » |

## Restes non tranchés
- « FDP » : confirmé le 2026-12-09, mots de l'utilisateur : « FDP veut dire PDF oui ».
- Point 4 : notes de bas de page (écrites par l'auteur, mais dans la marge du bas), titres de chapitres, tableaux. Réponse de l'utilisateur le 2026-12-09 : « c'est une bonne question à laquelle il faut voir comment une solution comme "Audible" de Amazon a résolut cela. En effet, tu parles de " notes de bas de page, les titres de chapitres et les tableaux" mais il est possible qu'il existe d'autres choses complexes comme des schémas, images, liens, numéro au dessus de mots genre "xxx²" et autres problèmes à gérer. » → traité en séance AI (barrière B1).
- Pièges de licence relevés dans la source, à vérifier (non vérifiés, ils viennent d'une IA) : licence qui interdit les modifications (CC ND), édition récente protégée (préface, notes, traduction) alors que le texte d'origine est libre, prolongations de guerre en France.

## Blocages déjà vus dans le SaaS v1 (avant l'étape 1)
- Étape 1 : aucun vrai dépôt, aucun script `check_ossature` : la condition du bouton ne peut pas être vérifiée.
- Étape 2 : le bouton demande exactement 1 phrase ; la demande en contient 2 (le but, puis la limite du tour 1). Elle est écrite dans une conversation avec une IA.
- Étape 5 faite avant l'étape 4 : l'utilisateur a tranché les sens avant que la matrice existe.
- Claude a lu la conversation source : il ne peut plus produire la matrice des sens sans la contaminer.
