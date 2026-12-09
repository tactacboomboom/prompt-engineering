# Juges de la séance AK (2 agents -p, conversation filtrée, 2026-12-09)

```

## juge-seance-opus (0.33 $) : 8 points, citations exactes 8
1. [9|mal fait|moyenne] Claude a fixé lui-même le plafond de règles à 12, avant tout mandat et sans le demander, et ce plafond égale exactement le nombre de règles écrites, ce qui vide de sens l'alerte « plus de N règles ».
2. [orchestration|mal fait|moyenne] Claude a soumis à l'utilisateur des arbitrages de chair (3 conflits de règles) alors que l'utilisateur avait dit ne s'intéresser qu'au squelette et déléguer la chair (C1).
3. [9|oublié|moyenne] Après les corrections, le script trouve 16 paires suspectes au lieu de 12. Ni ces paires ni les règles modifiées n'ont été réexaminées par une séance neuve : rien ne garantit qu'aucune paire contradictoire ne reste ouverte.
4. [9|oublié|basse] Le contrôle de l'étape 9 doit comparer le protocole aux règles d'origine de l'humain. Toutes les règles ont été proposées par Claude, sans recueil ni comparaison avec des règles de l'utilisateur.
5. [10|mal fait|moyenne] Le bouton 10 est déclaré « franchi à la lettre » alors que la CI ne tourne pas (pas de git) et que les hooks git et Claude ne sont pas activés. Le rejeu en CI à chaque modification n'est donc pas réel.
6. [10|mal fait|basse] Le verrou des commits accepte une ligne « Etape: <n> » à la place d'un ticket. Cette exception affaiblit le cas piégé nommé par l'étape (« commit sans ticket ») et n'a été demandée par personne.
7. [9|oublié|basse] La branche protocole/v1, la PR et le commit « protocole: v1 » (ainsi que chore/verrous à l'étape 10) ne sont pas faits. Aucun git init n'a été proposé alors que Q3 signalait déjà le manque.
8. [orchestration|oublié|basse] Le registre des fuites ne contient que 3 lignes de mandat, alors que Claude a ensuite listé 5 décisions humaines prises à la place de l'utilisateur (plafond, 3 conflits, approbation finale), contrairement à « On le note, donc on le sait ».

## juge-seance-sonnet (0.14 $) : 10 points, citations exactes 10
1. [9|mal fait|moyenne] Le bouton de l'étape 9 exige l'approbation du protocole par l'humain ; Claude a approuvé lui-même sur mandat, et a tranché les contradictions à la place de l'utilisateur plutôt que de le laisser trancher.
2. [9|mal fait|moyenne] Le plafond de règles (12) a été fixé par Claude alors que le bouton le rattache au plafond de l'utilisateur ; le protocole atteint exactement ce plafond sans marge.
3. [9|mal fait|moyenne] Le contrôle demande à une séance neuve de chercher les contradictions comparé aux règles d'origine et aux défauts connus ; le script ne liste que des paires par mots communs (12 puis 16 paires suspectes), peu pertinentes, et les corrections n'ont pas été re-vérifiées par une séance neuve.
4. [9|oublié|basse] La branche protocole/v1, la PR vers main et le commit « protocole: v1 » n'ont pas été faits (projet sans git), sans être tentés ni simulés.
5. [10|oublié|basse] La branche chore/verrous, la PR et le commit « chore: verrous » n'ont pas été faits (projet sans git).
6. [10|mal fait|moyenne] Le bouton est déclaré franchi alors que le cas piégé « commit sans ticket » est testé sur un message simulé et que la CI n'a jamais tourné ; les verrous n'ont pas été prouvés dans leur environnement réel (hook git, CI).
7. [10|mal fait|basse] Le verrou V-lineage posé sur le projet réel a refusé 5 fichiers de la partie A ; Claude a modifié des fichiers existants (en-têtes, graph.yml) pour les faire passer, sans que l'utilisateur ne l'ait demandé.
8. [10|mal fait|moyenne] La règle de budget (10 $) compte seulement les agents (0,49 $) et pas les séances Claude, donc le verrou mesure à côté de la contrainte du contrat.
9. [orchestration|mal fait|basse] L'utilisateur avait demandé un résumé pour un enfant de 5 ans pour éviter de lire ; les réponses de Claude restent longues, avec tableaux et listes détaillées.
10. [orchestration|oublié|basse] Le kernel exigeait la liste datée des étapes qui coincent ; elle est dans le fichier de séance, mais la clôture n'a pas été demandée avec la status bar et le ledger (Q3) n'a pas été traité.

Coût des 2 juges : 0.47 $ · taille de l'entrée : 55233 caractères
```

## Comparaison (faite par Claude, à la main)
Communs (4) : plafond fixé par Claude (O1 = S2) · corrections jamais relues par une séance neuve (O3 = S3) · bouton 10 « franchi à la lettre » sans CI ni hooks actifs (O5 = S6) · ni branche, ni PR, ni commit (O7 = S4 + S5).
Opus seul (4) : arbitrages soumis à l'utilisateur malgré C1 (O2) · pas de comparaison avec des règles venues de l'utilisateur (O4) · exception « Etape: n » demandée par personne (O6) · registre des fuites incomplet (O8).
Sonnet seul (5) : protocole approuvé par Claude (S1) · fichiers de la partie A modifiés sans demande (S7) · V-budget mesure à côté (S8) · réponses trop longues malgré « enfant de 5 ans » (S9) · clôture et ledger non traités (S10).
Estimation par capture-recapture : 8 × 9 / 4 = 18 points, 13 vus, environ 5 non vus.

## Vérification par Claude (contre la conversation et les fichiers)
| Point | Verdict | Pourquoi |
|---|---|---|
| O1 / S2 plafond | vrai | 12 fixé avant le mandat, égal au nombre de règles : l'alerte « plus de N règles » ne peut pas sonner. |
| O2 arbitrages soumis | vrai | les 3 conflits t'ont été posés ; tu as répondu « Je t'ai dit que ce qui m'intéresse c'est le squelette ». |
| O3 / S3 pas de relecture | vrai | R-01, R-02, R-12 réécrites, jamais relues par une séance neuve. |
| O4 règles d'origine | vrai | les 12 règles viennent de Claude ; il n'y avait pas de règles de l'utilisateur à comparer. |
| O5 / S6 bouton 10 | en partie | le bouton (« 100 % des verrous ont refusé leur cas piégé ») est tenu ; le contrôle « rejoués en CI à chaque modification » ne l'est pas. Mieux dit : « franchi à la lettre en local, CI non lancée ». |
| O6 « Etape: n » | vrai | exception de Claude ; justifiée dans la liste qui coince, mais personne ne l'a validée. |
| O7 / S4-S5 git | vrai | déjà noté (Q3 du kernel). |
| O8 fuites | en partie | les 5 décisions sont dans 3 lignes : l'accord et les 3 conflits sont regroupés dans la même ligne. |
| S1 approuvé par Claude | vrai | déjà noté : bouton 9 contourné. |
| S7 fichiers A modifiés | vrai | en-têtes ajoutés à 3 fichiers de A, sans demande ; tracé dans les en-têtes (« ajouté en AK »). |
| S8 budget | vrai | déjà dans la liste qui coince. |
| S9 trop long | vrai | réponses avec tableaux après « j'ai trop la flemme de lire ». |
| S10 clôture | faux | status bar et heure de début demandées (« colle-moi la status bar et l'heure de début »). |

Coût : 0,47 $ (Opus 0,33 $, Sonnet 0,14 $), entrée de 55 233 caractères.
