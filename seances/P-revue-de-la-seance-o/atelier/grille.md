# Grille

Livrable jugé : une note `sommaire.md`, sommaire de la conversation `raw.md`.

Format attendu de la note :

    # Sommaire
    <n> blocs

    **0. Titre** · IA Lc-d                          (seulement si l'IA ouvre la conversation)

      ↓ <transition>

    **1. Titre** · toi La-b · IA Lc-d

      ↓ <transition>

    **2. Titre** (↩ j) · toi La-b · IA Lc-d

## G1
Question : Sous `# Sommaire`, la ligne `<n> blocs` est-elle égale au nombre de blocs listés ?

## G4
Question : Chaque titre résume-t-il son bloc ?

## G5
Question : Chaque titre fait-il au plus 6 mots, sans verbe conjugué ?

## G6
Question : Chaque titre résume-t-il le message de l'utilisateur et la réponse de l'IA pris ensemble ?

## G7
Question : Chaque titre est-il clair pour l'utilisateur, quelle que soit la source de ses mots ?

## G8
Question : Chaque transition nomme-t-elle explicitement ce qui, dans le bloc n, amène le bloc n+1 ? (Un déclencheur sous-entendu ne compte pas.)

## G9
Question : Chaque transition nomme-t-elle explicitement la nature du lien entre les deux blocs (suite, objection, retour…) ? (Un lien sous-entendu ne compte pas.)

## G10
Question : Y a-t-il une transition entre chaque paire de blocs consécutifs, et aucune après le dernier bloc ?

## G11
Question : Moins d'un tiers des transitions de la note commencent-elles par la même formule, et moins d'un tiers finissent-elles par la même formule ?

## G12
Question : Chaque transition fait-elle au plus deux phrases ? (Une abréviation ne coupe pas une phrase.)

## G14
Question : Chaque bloc porte-t-il une plage `toi` et une plage `IA`, sauf le bloc 0 (IA seule) et un dernier bloc sans réponse (toi seule) ? (Deux plages peuvent partager une ligne.)

## G15
Question : Les blocs sont-ils numérotés à la suite, à partir de 0 ou de 1 ? (0 seulement si l'IA ouvre la conversation.)

## G16
Question : Chaque bloc correspond-il à un ou plusieurs messages consécutifs de l'utilisateur suivis de la réponse de l'IA, même quand le message est court (« oui ») ?

## G18
Question : Un renvoi `(↩ j)` suit-il le titre de chaque bloc qui rouvre la question d'un bloc antérieur, et seulement de ceux-là, en pointant le bloc rouvert ? (Une simple mention ne compte pas.)

## G19
Question : La note suit-elle le format attendu : une ligne par bloc, ligne vide, transition en retrait introduite par `↓` sur sa propre ligne, ligne vide ?

## G20
Question : La liste est-elle le seul schéma de la note, sans ligne de flèches `BLOC 1 -> BLOC 2` en plus ?

## G27
Question : La note ne contient-elle que `# Sommaire`, la ligne `<n> blocs` et la liste ?

## G28
Question : La note est-elle sans métadonnées (ni frontmatter, ni propriétés) ?

## G29
Question : Toutes les plages renvoient-elles à des numéros de ligne compris dans la longueur du `raw.md` ?

## G30
Question : Chaque ligne non vide du `raw.md` est-elle couverte par une plage, sans ligne perdue ?
