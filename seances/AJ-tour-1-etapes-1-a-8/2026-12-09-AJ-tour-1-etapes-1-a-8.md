# Séance AJ — tour 1 : le projet « livre audio » dans les étapes 1 à 8 du SaaS v1 (2026-12-09)

Kernel d'entrée : `seances/AI-briser-les-barrieres/kernel-AJ.md`. Go de l'utilisateur : « Go ! » (2026-12-09).

## Micro but (porte : 5 oui, validé par « Go ! »)
« Aujourd'hui je fais passer le projet "livre PDF en livre audio" par les étapes 1 à 8 du SaaS v1, pour ["tester si le squelette porte le sens"], c'est fait quand l'étape 8 est franchie et que la liste datée des étapes qui coincent existe. »

## DoD
1. Chaque étape de 1 à 8 a une sortie dans `projet/`, ou la raison écrite de son blocage.
2. Les étapes 4, 6 et 7 sont faites par des agents neufs, isolés, qui ne voient ni `freins-attendus.md` ni la conversation source.
3. Les choix des étapes 5 et 8 viennent de l'utilisateur [« c'est moi qui juge le résultat »] ; les questions de domaine sont tranchées par Claude avec D2 du kernel.
4. La liste datée des étapes qui coincent existe (en bas de ce fichier).

## Coût accepté
5 agents (2 à l'étape 4, 1 à l'étape 6, 2 à l'étape 7), environ 2 $ ; arrêt si le total dépasse 3 $.

## Phrase de l'utilisateur (étape 2, ses mots)
« Transformer un livre PDF libre de droits en livre audio en français, lu en entier et découpé en chapitres comme le livre, qui ne garde que le texte de l'auteur ; je vois ce qui a été retiré avant l'écoute, et c'est moi qui juge le résultat. »

## Étapes qui coincent (2026-12-09)
| Étape | Ce qui coince | Type |
|---|---|---|
| 1 Dépôt | Pas de vrai dépôt : dossiers créés dans `projet/`, sans `git init` ; la protection de main est impossible en local. Le bouton passe sur les dossiers seuls. | condition invérifiable |
| 2 Horizon | La phrase part d'une v2 proposée par l'IA (séance AI). Le bouton passe quand même : il regarde le journal d'appels du projet, vide, pas la contamination réelle. | contrôle qui mesure un objet voisin |
| 3 Version zéro | Pas de hook pre-commit : l'immuabilité est testée par l'empreinte, dans le script. | condition simulée |
| 4 Sens | 17 termes et 70 lectures, avec des termes qui se chevauchent (« lu » et « lu en entier », « libre de droits » et « livre PDF libre de droits ») : un écran « une question à la fois » serait trop long. Grille cachée de la séance AH : 5 freins sur 5 retrouvés. | taille |
| 5 Trancher | 14 termes sur 17 tranchés par Claude (consigne : pas de question de domaine), alors que le bouton exige « provenance = humain ». Exemples et contre-exemples pas faits. | le bouton contredit une consigne du projet |
| 6 Phrase claire | La v1 fait 260 mots : « aucun mot sans décision, rien de perdu » produit ta phrase plus des décisions collées, pas une phrase claire. Le bouton est passé (« Oui, le sens est bon »). | sens et forme en tension |
| 7 Juges | Le résidu passe de 0 à 36 : chaque décision crée de nouveaux termes. « Résidu ≤ tour précédent » compare les termes de la v0 à ceux de la v1, donc deux objets différents. Le bouton n'est franchi que par le statut « non tranché, renvoyé au PRD », posé par Claude. | critère mal défini |
| 8 Mesure | Les 7 champs sont proposés par Claude et validés par l'utilisateur : l'étape humaine devient une validation. « Commit antérieur à toute mesure » : commit fait à la clôture. | rôle humain réduit |

**Faite ou franchie ?** Les 8 étapes sont *faites* (chacune a sa sortie). Les boutons 5 et 7 ne sont *pas franchis à la lettre* : dans le vrai SaaS, on serait restés bloqués à l'étape 5. On a continué pour tester la suite, d'où « contourné ». Utilisateur : « C'est pile ça que je veux faire apparaître dans un premier tour du squelette. »
Pour les franchir pour de vrai : étape 5, l'utilisateur confirme ou change les 14 choix de Claude ; étape 7, revoir la règle du bouton, ou renvoyer les 36 malentendus à l'étape 5.

## Coût réel
5 agents, 0,41 $ (plafond : 3 $) ; 2 juges de séance, 0,48 $ ; session 3,21 $. Total 4,10 $. Journal : `projet/registres/appels-agent.jsonl`.

## DoD
1. Oui : chaque étape de 1 à 8 a sa sortie dans `projet/` (`horizon/` : brut, v0, matrice, décisions, résidus, v1, jugement, contrat).
2. Oui : agents lancés hors des projets (`ateliers/AJ-tour1`), sans outils, avec seulement la phrase (étape 4), les choix (étape 6), v0 et v1 (étape 7).
3. Oui : questions 14, 16, 17 et étape 8 tranchées ou validées par l'utilisateur ; le domaine par Claude, avec sa source dans `decisions-sens.md`.
4. Oui : cette liste.
