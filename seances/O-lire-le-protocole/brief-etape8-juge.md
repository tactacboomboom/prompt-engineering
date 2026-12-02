# Brief, étape 8 : juger une note de sommaire

La racine du projet et le dossier de la conversation te sont donnés dans le message.

## Lis
1. `seances/O-lire-le-protocole/grille-figee.md` (depuis la racine) : format et questions.
2. Dans le dossier : `raw.md` (avec numéros de ligne) et la note `0-*-sommaire.md`.
Rien d'autre.

## Juge
Seulement ces 10 questions de la grille : G4, G5 (partie « sans verbe conjugué »), G6, G7, G8, G9, G11, G12, G16, G18. Les autres sont vérifiées par script.
Pour chaque question : oui ou non, pour la note entière. Si non, liste les blocs fautifs. Chaque verdict cite au moins un passage exact, entre « », de la note ou du `raw.md` avec son numéro de ligne.

## Écris
Un seul fichier, au chemin donné dans le message (hors du vault) :

    ## G<k>
    Verdict : <oui | non>
    Blocs fautifs : <liste ou « aucun »>
    Citation : « <passage exact> » (<note | raw L<n>>)

## Interdit
Modifier tout fichier ; écrire ailleurs ; corriger la note ; toute commande git. Ne cite pas plus de 15 mots d'affilée du `raw.md`.

## Réponse finale
Seulement le nombre de « non ».
