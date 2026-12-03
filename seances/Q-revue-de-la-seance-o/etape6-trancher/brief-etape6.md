# Brief, étape 6 : regrouper les cas limites en doutes à trancher

## Contexte
Le but `bac-0/but.md` décrit une revue à produire (un livrable). La grille `bac-0/grille.md` contient des questions oui/non qu'un juge posera au livrable. Le fichier `bac-0/cas-gardes.md` contient 53 cas limites : pour une question de la grille, une situation où un juge honnête pourrait répondre oui, et un autre non.
Une personne va trancher ces doutes. Elle ne connaît pas la grille ni ses codes, et elle sature au-delà d'une dizaine de questions.

## Ta tâche
Lis les trois fichiers en entier. Regroupe les cas qui posent le même doute général, même si leurs questions diffèrent. Pour chaque groupe, écris un doute : une question simple, un exemple concret, et 2 ou 3 options qui reprennent les lectures des cas.
- 10 doutes au plus.
- Chaque cas va dans un seul doute, ou dans la liste des isolés s'il ne partage son doute avec aucun autre cas.
- Pistes de départ, à garder, changer ou compléter librement (doutes communs déjà repérés) :
  - un nombre mis en avant, avec le reste relégué, constitue-t-il un plafond ?
  - une notation ou une mention équivalente vaut-elle la forme littérale demandée ?
  - une mesure qui ne couvre qu'une partie de son objet suffit-elle ?
  - une colonne qui reprend une autre mesure sous un second intitulé mesure-t-elle ce second objet ?
  - une mention d'absence ou d'impossibilité à la place d'une valeur satisfait-elle « chaque mesure » ?
  - un intervalle brut incluant des attentes ou des pauses vaut-il le temps propre d'un acteur ?
  - une déclaration sans élément qui la démontre suffit-elle ?

## Permis
- Lire les trois fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-1/doutes.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier.
- Trancher un doute, recommander une option, ordonner les options pour en favoriser une.
- Ajouter dans une option une exigence absente du but et des lectures des cas.
- Écrire dans les lignes Question, Exemple et Option un code de la grille ou des cas (R…, Q…, K…), ou le mot « grille » : des mots simples seulement.
- Modifier quoi que ce soit d'autre.

## Format de sortie
Markdown, rien d'autre que ceci :

    ## D<n>
    Cas : K<a>, K<b>, …
    Question : <le doute, en une phrase simple, terminée par « ? »>
    Exemple : <une situation concrète du livrable, en une phrase>
    Option A : <une lecture, en une phrase>
    Option B : <l'autre lecture, en une phrase>
    Option C : <facultative : une lecture intermédiaire présente dans les cas>

Puis, une seule fois :

    ## Isolés
    Cas : K<x>, K<y>, …   (ou « Cas : aucun »)

Exemple de forme (sujet inventé, sans rapport avec le but) :

    ## D1
    Cas : K4, K9
    Question : Une date approximative suffit-elle quand on demande une date ?
    Exemple : le rapport annonce la livraison « fin mars », sans jour précis.
    Option A : oui, une date approximative est une date.
    Option B : non, il faut un jour précis qu'on puisse vérifier.

## Sortie
Ta réponse finale : seulement « <n> doutes, <m> cas isolés, <t> cas placés ».
