# Brief, étape 6 : arbitrer et écrire la jurisprudence

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient les questions oui/non qu'un juge posera au livrable. `bac-0/cas-gardes.md` contient des cas limites ; `bac-0/doutes.md` les regroupe en 10 doutes (D1 à D10) et un cas isolé.
Deux agents ont tranché ces doutes chacun de leur côté : `bac-0/decisions-1.md` et `bac-0/decisions-2.md`. Ils peuvent diverger sur le choix, ou sur une partie de la règle.

## Ta tâche
Lis les six fichiers en entier. Pour chaque doute et chaque cas isolé, écris la règle finale :
- si les deux décisions disent la même chose, reprends-la en une phrase claire ;
- si elles divergent, même sur un détail de leur règle, choisis la lecture la plus fidèle au texte du but et nomme le point tranché.
Chaque règle doit donner un verdict cohérent pour chacun des cas rattachés au doute, y compris ceux qui portent sur un interdit. Une règle précise seulement comment lire une exigence déjà dans le but : elle n'en ajoute aucune.

## Permis
- Lire les six fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/jurisprudence.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Modifier quoi que ce soit d'autre.
- Ajouter une exigence absente du but.
- Utiliser dans la ligne « Règle » un code de la grille ou des cas (R…, Q…, K…).

## Format de sortie
Markdown, rien d'autre que ceci, un bloc par doute puis par cas isolé :

    ## D<n>   (ou ## K<x>)
    Accord : oui|non
    Point tranché : <si Accord non : le point de divergence et la lecture retenue, en une phrase ; sinon « aucun »>
    Règle : <la règle finale, en une ou deux phrases, applicable au livrable par un juge>
    Citation : « <passage du but copié mot pour mot, sans guillemets « » à l'intérieur> »

## Sortie
Ta réponse finale : seulement « <n> règles, <m> désaccords tranchés ».
