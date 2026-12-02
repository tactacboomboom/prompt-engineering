# Brief, étape 4 : rédiger la grille oui/non

Chemins donnés depuis la racine du projet ; la racine t'est donnée dans le message qui accompagne ce brief.

## Ta tâche
Lis `seances/O-lire-le-protocole/etape3-criteres.md`. La liste finale est donnée dans sa section « Décisions de la séance » : 26 critères (N1, N4 à N12, N14 à N29). N29 n'a pas de bloc à lui : son texte est dans cette section. Ignore N2, N3, N13 et la section « Écartés ».

Pour chaque critère retenu, écris exactement une question fermée qui permet à un juge de dire oui ou non en regardant le livrable, et le type de preuve attendu.

Le livrable jugé plus tard : pour chacune des 6 conversations, une note du vault qui contient le sommaire de ses blocs de questions-réponses.

## Permis
Lire `etape3-criteres.md` ; écrire un seul fichier, celui indiqué dans le message.

## Interdit
- Lire tout autre fichier.
- Ajouter, retirer, fusionner ou reformuler le sens d'un critère. Une question par critère, un critère par question.
- Dire comment produire le livrable. Aucune commande git, aucune autre modification.

## Format de sortie
Markdown, rien d'autre que ceci, répété pour chaque critère, dans l'ordre :

    ## G<k> (N<k>)
    Question : <question fermée, finit par « ? »>
    Preuve : <script | lecture | script et lecture> : <ce que le juge regarde ou compte>

Règles :
- `G<k>` reprend le numéro du critère (G1 pour N1, G29 pour N29).
- « script » quand un programme peut répondre seul (compter, comparer des empreintes, vérifier une présence) ; « lecture » quand il faut comprendre le texte.
- Une question ne vérifie qu'une chose.

## Réponse finale
Seulement le nombre de questions écrites, par type de preuve.
