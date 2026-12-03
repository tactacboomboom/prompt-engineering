# Rapport de l'étape 10 (séance Q, 2026-12-03)

Écrit par l'IA orchestratrice, sans agent (budget dépassé). La décision de l'étape 10 (quoi corriger) reste à l'utilisateur.

## Le livrable
`etape7-executer/revue-O.md` : 613 lignes. Il contient les métriques (15 lignes d'étape), la comparaison des étapes, 177 fuites (fusion script et IA), des constats, 11 points d'évaluation et 55 changements (PH-1 à PH-55).

## Où se concentrent les échecs (étape 8, 4 juges)
- Accord des juges : 54/57 (95 %), kappa 0,74 ; 114/114 citations présentes (`scripts/verif_citations.py`).
- 3 désaccords (Q27, Q29, Q33), tranchés par l'orchestrateur après vérification dans les traces, à la place de l'utilisateur : tous « non ». Q29 et Q33 contiennent des faits faux (2 249 lignes « horodatées » pour 451 ; réponses « oui » à l'étape 6 de O, alors que le thème 2 a été refusé puis validé par « a) »).
- Verdict final : **49 oui, 8 non**. Les non sont Q21, Q22, Q23 (prévu, réel, écart : incomplets pour certaines mesures), Q27 (horodatages des durées déduites), Q29, Q33 (faits faux), Q39 (mentions voisines à la place de « sans règle »), Q53 (des changements qui n'empêchent pas leur fuite de se reproduire).
- Concentration : les **métriques** (5 non sur 8). Le producteur a mesuré plus que les traces ne permettaient de prouver.

## Ce que les juges ont laissé passer (étape 9)
- Tirage par script (graine = empreinte du livrable), 9 éléments ; vérifiés par un agent Sonnet isolé : **7 exacts, 2 faux**. Attendu écrit avant (par l'IA) : au plus 2 faux. Tenu, à la limite.
- Les 2 faux (S42, S46 : longueurs de commandes) ne viennent pas du producteur mais de l'**outil de l'orchestrateur** : `scripts/extraire_log.py` tronque les commandes avec le marqueur « […+N car.] », compté comme du texte par le script de détection. Aucun juge ne l'a vu.
- Taux de fuite mesuré : 2 sur 9 éléments tirés, environ 22 %.
- Correction du script de tirage après un premier tirage, même graine (`etape9-reel/attendu-avant-tirage.md`).

## Fuites de la séance Q elle-même
1. **Les briefs de l'orchestrateur ne passent par aucune étape du protocole** (vu par l'utilisateur). Preuves : le critère « vérifiabilité » ajouté au brief des trancheurs (étape 6) ; la règle « un fait faux vaut non » ajoutée au brief des juges (étape 8) ; le format de troncature de `extraire_log.py` (étape 7), cause des 2 faux de l'étape 9.
2. **Part humaine sans plafond** : 40 questions à l'étape 2 ; l'étape 6 abandonnée dès la première question ; étapes 6, 8 (désaccords), 9 et 10 déléguées à l'IA. P22, comme en O.
3. **Dépassement de coût** : 5 à 7 $ annoncés pour les étapes 6 à 10, puis 10 à 12 $ ; réel 19,15 $ (étape 6 : 2,32 $ ; étape 7 : 12,37 $, dont la phase 2 du producteur 8,63 $ ; étape 8 : 3,84 $ ; étape 9 : 0,62 $). Cause : estimation non calée sur la taille des traces lues (le producteur a relu le transcript de 245 Ko sur 31 tours).
4. **Données privées dans une sortie d'agent** : `fuites-script.md` cite e-mail, chemins locaux et noms de conversations du vault ; gardé hors de git.
5. **Épuisement de l'utilisateur** : « il m'épuise plus que avant de l'utiliser et avec mon ancienne façon de fonçer ».

## Décisions à prendre par l'utilisateur
Voir le point final de la séance : quand utiliser le protocole, et comment couper la fractale des briefs.
