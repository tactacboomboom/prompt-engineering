# Bilan de la séance AT (2026-12-11)

Début fourni par l'utilisateur : 13:38. Contrat : `contrat-AT.md`. Aucun contenu de la conversation décomposée n'est écrit ici.

## Critères de fin

| # | Critère | Résultat |
|---|---|---|
| 1 | `cmp` de l'original avec `raw.md` avant de vider l'INBOX | Réussi (87 913 octets identiques) |
| 2 | `test -s` sur `raw.md` et `N1.md` à `N4.md` | Réussi, 5 fichiers |
| 3 | INBOX vide | Réussi (0 entrée) |
| 4 | Citations de N1 retrouvées à leur ligne de `raw.md` | Réussi : 61 citations, 0 écart. Premier passage : 1 citation mal recopiée (un mot oublié) et 4 citations hors du format contrôlé ; toutes corrigées puis recontrôlées |
| 5 | Ni le slug ni le nom du fichier source dans ce dépôt | Réussi (`grep -rF` : rien) |
| 6 | Accords de l'utilisateur | N1 accepté (« ok ») ; concepts et tags acceptés (« oui ») sur la recommandation : 3 notes, 4 termes |

## Ce qui a été écrit, et où

- Vault provisoire du Drive, `1 - CONVERSATIONS/<slug>/` : `raw.md`, `N1.md`, `N2.md`, `N3.md`, `N4.md`.
- Vault provisoire, `2 - CONCEPTS/` : 3 notes.
- Vault provisoire, `REF/tags.md` : 4 termes ajoutés (3 dans IDEA, 1 dans STRUCT), rien retiré.
- Ce dépôt : `contrat-AT.md`, ce bilan.

## Limites

- Seul N1 a ses citations contrôlées par script ; N2 à N4 renvoient aux lignes sans contrôle. Le script protège de l'invention, pas du sens faux : aucun juge n'a relu le classement.
- Aucun fait externe cité par la conversation n'a été recontrôlé.
- Les rapprochements de tags sont faits sur le nom seul : les notes de concepts existantes sont sur le PC fixe.
- La conversation renvoie à des pièces (tableau, fichiers) qui ne sont pas dans le vault provisoire.
- L'ARC de N4 est choisi par défaut ; la date de N4 est celle de la décomposition.

## À faire au retour sur le PC fixe

- Fusionner `REF/tags.md` (base du 26/11 + 4 ajouts) avec la version du PC fixe, sans écraser.
- Rapprocher les 3 notes de concepts et les 5 termes restés candidats (liste dans N3) des concepts existants.
- Déplacer le dossier de conversation vers le vault du projet.

## Écarts au skill, décidés par le contrat

- Citations de N1 numérotées et contrôlées par script.
- Concepts et tags écrits après accord, et non directement.
- Pièces jointes non lues.
