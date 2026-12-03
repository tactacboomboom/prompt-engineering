# Brief, juge de la jurisprudence

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). `bac-0/cas-gardes.md` contient des cas limites ; `bac-0/doutes.md` les regroupe en doutes D1 à D10 et un cas isolé. Un agent a écrit une règle finale par doute (`bac-0/jurisprudence.md`) ; elle sera ajoutée au but et appliquée par des juges au livrable.
Consignes des règles : préciser comment lire une exigence déjà dans le but, sans en ajouter ; donner un verdict cohérent pour chaque cas rattaché au doute ; s'appuyer sur un passage du but.

## Ta tâche
Lis les quatre fichiers en entier. Pour chaque règle, réponds :
- J1 : la règle n'ajoute-t-elle aucune exigence absente du but ? (oui/non)
- J2 : la règle est-elle cohérente avec elle-même et donne-t-elle un verdict clair pour chaque cas rattaché ? (oui/non)
- J3 : la citation appuie-t-elle la règle ? (oui/non)
- J4 : la règle est-elle compatible avec les autres règles ? (oui/non)

## Permis
- Lire les quatre fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Trancher autrement, corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les règles qui ont au moins un « non », un bloc chacune :

    ## D<n>   (ou ## K<x>)
    J1 : oui|non · J2 : oui|non · J3 : oui|non · J4 : oui|non
    Preuve : <passage copié mot pour mot d'un des fichiers>
    Raison : <une phrase>

Puis : `Total : <n> règles lues, <m> règles avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
