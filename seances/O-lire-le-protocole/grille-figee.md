# Grille figée (étape 6, 2026-12-02)

Base : `etape4-grille.md` (26 questions). Révisée par l'IA de séance selon `etape6-decisions.md` (thèmes 1 à 7). G30 est ajoutée (thème 1 : « aucune ligne perdue »). Correspondance un pour un non revérifiée par un agent après cette révision.

Livrable jugé : dans chacun des 6 dossiers de conversation du vault, une note `0-<préfixe>-sommaire.md`.

Format attendu d'une note (thèmes 2 et 4) :

    # Sommaire
    <n> blocs

    **0. Titre** · IA Lc-d                          (seulement si l'IA ouvre la conversation)

      ↓ <transition>

    **1. Titre** · toi La-b · IA Lc-d

      ↓ <transition>

    **2. Titre** (↩ j) · toi La-b · IA Lc-d

## G1 (N1)
Question : Sous `# Sommaire`, la ligne `<n> blocs` est-elle égale au nombre de blocs listés ?
Preuve : script : comparer le nombre annoncé au nombre de lignes de bloc

## G4 (N4)
Question : Chaque titre résume-t-il son bloc ?
Preuve : lecture : titre comparé aux lignes du bloc dans le `raw.md`

## G5 (N5)
Question : Chaque titre fait-il au plus 6 mots, sans verbe conjugué ?
Preuve : script et lecture : nombre de mots (script), absence de verbe conjugué (lecture)

## G6 (N6)
Question : Chaque titre résume-t-il le message de l'utilisateur et la réponse de l'IA pris ensemble ?
Preuve : lecture : titre comparé aux deux plages réunies

## G7 (N7)
Question : Chaque titre est-il clair pour l'utilisateur, quelle que soit la source de ses mots ?
Preuve : lecture : clarté pour l'utilisateur (lecteur actuel), non provenance des mots

## G8 (N8)
Question : Chaque transition nomme-t-elle explicitement ce qui, dans le bloc n, amène le bloc n+1 ?
Preuve : lecture : un déclencheur sous-entendu ne compte pas

## G9 (N9)
Question : Chaque transition nomme-t-elle explicitement la nature du lien entre les deux blocs (suite, objection, retour…) ?
Preuve : lecture : un lien sous-entendu ne compte pas

## G10 (N10)
Question : Y a-t-il une transition entre chaque paire de blocs consécutifs ?
Preuve : script : n blocs, n-1 transitions, aucune paire consécutive sans transition, aucune après le dernier bloc

## G11 (N11)
Question : Moins d'un tiers des transitions de la note commencent-elles par la même formule, et moins d'un tiers finissent-elles par la même formule ?
Preuve : script et lecture : premiers et derniers mots comparés (script), formule réelle ou hasard (lecture)

## G12 (N12)
Question : Chaque transition fait-elle au plus deux phrases ?
Preuve : script et lecture : le script signale les transitions suspectes, la lecture tranche ; une abréviation ne coupe pas une phrase

## G14 (N14)
Question : Chaque bloc porte-t-il une plage `toi` et une plage `IA`, sauf le bloc 0 (IA seule) et un dernier bloc sans réponse (toi seule) ?
Preuve : script : présence et ordre des plages ; deux plages peuvent partager une ligne

## G15 (N15)
Question : Les blocs sont-ils numérotés à la suite, à partir de 0 ou de 1 ?
Preuve : script : suite des numéros sans trou ni doublon ; 0 seulement si l'IA ouvre la conversation

## G16 (N16)
Question : Chaque bloc correspond-il à un ou plusieurs messages consécutifs de l'utilisateur suivis de la réponse de l'IA, même quand le message est court (« oui ») ?
Preuve : script et lecture : plages confrontées au `raw.md` (script), limites des messages (lecture)

## G17 (N17)
Question : Les `raw.md` sont-ils restés intacts ?
Preuve : script : empreintes avant et après la production

## G18 (N18)
Question : Un renvoi `(↩ j)` suit-il le titre de chaque bloc qui rouvre la question d'un bloc antérieur, et seulement de ceux-là, en pointant le bloc rouvert ?
Preuve : lecture : une simple mention ne compte pas ; le renvoi pointe le bloc dont la question est rouverte

## G19 (N19)
Question : La note suit-elle le format attendu : une ligne par bloc, ligne vide, transition en retrait introduite par `↓` sur sa propre ligne, ligne vide ?
Preuve : script : structure de chaque note comparée au format ci-dessus

## G20 (N20)
Question : La liste est-elle le seul schéma de la note, sans ligne de flèches `BLOC 1 -> BLOC 2` en plus ?
Preuve : script : absence de chaîne `->` hors des transitions

## G21 (N21)
Question : Le livrable se limite-t-il aux 6 notes de sommaire ?
Preuve : script : aucun autre fichier créé ou modifié dans le vault, hors les 6 notes

## G22 (N22)
Question : Chacun des 6 dossiers de conversation a-t-il sa note ?
Preuve : script : présence de `0-<préfixe>-sommaire.md` dans chacun des 6 dossiers

## G23 (N23)
Question : Le livrable est-il exempt de sommaire global et de lien vers les notes d'autres conversations ?
Preuve : script : aucun fichier réunissant plusieurs sommaires ; aucun lien `[[…]]` vers un autre dossier

## G24 (N24)
Question : Les notes sont-elles dans le vault ?
Preuve : script : chemins sous `PROMPT ENGINEERING/1 - CONVERSATIONS/`

## G25 (N25)
Question : Chaque dossier a-t-il exactement une note de sommaire, nommée `0-<préfixe>-sommaire.md` avec le préfixe de ses notes N1 à N4 ?
Preuve : script : nombre et nom des notes par dossier

## G26 (N26)
Question : Chaque note est-elle dans le dossier existant de sa conversation, sans autre fichier ajouté dans ce dossier ?
Preuve : script : liste des fichiers avant et après

## G27 (N27)
Question : La note ne contient-elle que `# Sommaire`, la ligne `<n> blocs` et la liste ?
Preuve : script : aucune autre ligne (introduction, conclusion)

## G28 (N28)
Question : La note est-elle sans métadonnées ?
Preuve : script : pas de frontmatter ni de propriétés

## G29 (N29)
Question : Toutes les plages d'une note renvoient-elles au seul `raw.md` de son dossier ?
Preuve : script : numéros de ligne compris dans la longueur de ce `raw.md`

## G30 (thème 1)
Question : Chaque ligne non vide du `raw.md` est-elle couverte par une plage, sans ligne perdue ?
Preuve : script : union des plages comparée aux lignes non vides du `raw.md`
