# Brief, juge de la fusion et du tri

## Contexte
Deux agents ont listé des questions d'ambiguïté sur le but `bac-0/but.md` (`bac-0/questions-A.md`, `bac-0/questions-B.md`). Un troisième les a fusionnées (`bac-0/questions-fusionnees.md`) ; un quatrième a classé les questions fusionnées (`bac-0/tri.md`).
Consignes de la fusion : une question fusionnée regroupe des questions qui portent sur la même ambiguïté ; elle ne répond pas, ne choisit aucun sens, ne recommande rien et n'ajoute aucune ambiguïté absente des questions d'origine. Une question n'est écartée que si le but y répond mot pour mot.
Consigne du tri : CHANGE = selon la réponse, ce que produira le travail décrit dans le but sera différent (contenu, périmètre ou forme) ; DÉTAIL = la réponse ne change pas, ou presque pas, ce qui sera produit.
Identifiant d'une question d'origine : `<A ou B>·<terme>·<Qn>`, où <terme> est le titre `## <terme>` sous lequel elle se trouve.

## Ta tâche
Lis les cinq fichiers en entier. Pour chaque question fusionnée F, réponds :
- G1 : la question est-elle une vraie question ouverte, sans réponse, choix de sens ni recommandation ? (oui/non)
- G2 : toutes ses questions d'origine portent-elles sur la même ambiguïté qu'elle ? (oui/non)
- G3 : son classement dans `tri.md` respecte-t-il la consigne du tri ? (oui/non)
Puis, une seule fois pour tout le fichier :
- G4 : chaque question écartée l'est-elle à juste titre (le but y répond mot pour mot) ? (oui/non)

## Permis
- Lire les cinq fichiers de `bac-0/`.
- Écrire un seul fichier : `bac-2/verdict.md`. Tu as l'autorisation de l'écrire sans demander.

## Interdit
- Lire tout autre fichier. Corriger ou réécrire quoi que ce soit. Modifier quoi que ce soit d'autre.

## Format de sortie
Ne liste que les F qui ont au moins un « non », un bloc chacune :

    ## F<n>
    G1 : oui|non · G2 : oui|non · G3 : oui|non
    Preuve : « <passage copié mot pour mot d'un des fichiers> »
    Raison : <une phrase>

Puis `G4 : oui|non` avec une phrase, puis : `Total : <n> F lues, <m> F avec au moins un non.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
