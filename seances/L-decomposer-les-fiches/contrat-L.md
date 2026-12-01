# Contrat de la séance L

Écrit le 2026-12-01, en séance K, après accord de l'utilisateur. À exécuter dans une séance neuve : la séance K a lu les notes et l'essai.

## Objet
Décomposer les deux fiches de `3 - SOURCES`, traces d'une session Claude Code d'où partent les 5 conversations déjà décomposées.

## Entrée
- Les deux fiches restent dans `3 - SOURCES` : ni déplacées, ni modifiées, ni supprimées. L'INBOX ne sert pas.
- Les deux fiches forment **une seule conversation** : une seule décomposition, dans un dossier neuf de `1 - CONVERSATIONS` : `raw.md`, N1 à N4 et l'annexe. Les notes de concept vont dans `2 - CONCEPTS`.
- Rien n'est écarté : tout le contenu des deux fiches est à décomposer, jargon de session compris (décision de l'utilisateur).
- `raw.md` = la fiche principale (la plus grande), puis l'autre, mises bout à bout sans changement.

## Réussi si
1. `raw.md`, N1 à N4 existent, produits avec `n1n4` tel quel. Seuls écarts : pas d'INBOX, deux sources dans un `raw.md`.
2. Les deux fiches sont intactes : sha256 commençant par `afb5cf077f79e02d` (la plus grande) et `5e54edefe8796e3a`. `raw.md` est égal à leur mise bout à bout, comparé par script.
3. Les 22 propriétés sont reprises dans N1 en 22 entrées, pas 44 : chacune réunit ce qu'en disent les deux fiches, avec le statut écrit, compté par script. Un écart entre les deux fiches est noté comme une tension.
4. Les concepts ont leur note, avec la source : note nouvelle, ou note existante enrichie sans changer le texte d'avant (comparé par script). Toute note de concept utilisée cite cette décomposition dans `sources`.
5. Une annexe contient les 9 rubriques de l'utilisateur : attributs, noms essentiels, axiomes, concepts, tensions, noyaux, disciplines, sous-disciplines, personnages. Chaque entrée cite sa ligne de `raw.md` ou porte « déduit ». Rubrique vide : « aucun trouvé dans ce qui a été lu ».
6. Un bilan face à `but.md`, sans contenu privé.

## Hors contrat
Modifier `n1n4`. Annexe des 5 autres conversations. Consolider les liens, nettoyer les notes, SQLite, vue graphique, skill de décomposition.

## Limites
- Rien de privé dans `seances/`. Aucun agent ni commit sans accord.
- Status bar demandée avant N2. Arrêt à 70 % de contexte.
- Contrôle à l'aveugle du contrat : sauté.
