# Brief : juger une note de sommaire

Tu travailles seul : personne ne répondra à une question. **Tu es autorisé à créer le fichier de sortie décrit plus bas, sans demander.** C'est le seul fichier que tu as le droit de créer.

## Lis
1. `bac-0/grille.md` : format et questions.
2. `bac-0/raw.md` (avec numéros de ligne) et `bac-1/sommaire.md`.
Rien d'autre.

## Juge
Seulement ces 10 questions de la grille : G4, G5 (partie « sans verbe conjugué »), G6, G7, G8, G9, G11, G12, G16, G18. Les autres sont vérifiées par script.
Pour chaque question : oui ou non, pour la note entière. Si non, liste les blocs fautifs. Chaque verdict cite au moins un passage exact, entre « », de la note ou du `raw.md` avec son numéro de ligne.

## Écris
Un seul fichier : `bac-2/verdicts.md`, au format suivant, une section par question :

    ## G<k>
    Verdict : <oui | non>
    Blocs fautifs : <liste ou « aucun »>
    Citation : « <passage exact> » (<note | raw L<n>>)

## Interdit
Modifier ou supprimer un fichier existant ; corriger la note ; créer un autre fichier ; lire ou écrire hors de `bac-0`, `bac-1` et `bac-2` ; toute commande git. Ne cite pas plus de 15 mots d'affilée du `raw.md`.

## Réponse finale
Seulement le nombre de « non ».
