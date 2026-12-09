# Juges de la séance AJ (2 agents -p, conversation filtrée, 2026-12-09)

```

## juge-seance-opus (0.34 $) : 16 points, citations exactes 16
1. [1|mal fait|moyenne] Le dépôt n'est pas un vrai dépôt git : pas de git init, main n'est pas protégée et il n'y a pas de commit « chore: ossature v1 ». Le bouton est pourtant déclaré franchi alors qu'il exige une protection de main active.
2. [2|oublié|basse] L'utilisateur n'a pas été invité à relire sa phrase avant qu'elle soit figée, alors que le contrôle de l'étape 2 le prévoit.
3. [2|mal fait|moyenne] Le bouton de l'étape 2 est déclaré franchi alors que la phrase reprend une v2 proposée par l'IA. Le journal d'appels est vide seulement parce que le projet simulé vient d'être créé.
4. [3|mal fait|moyenne] Aucun hook pre-commit n'a été mis en place pour l'immuabilité, et le commit « horizon: H-001 v0 » n'a pas été fait. Le test de modification est simulé par le script.
5. [orchestration|oublié|haute] Aucun des commits, branches et tags exigés par les étapes 3 à 8 n'a été fait : branche horizon/H-001, commits par étape, fusion dans main, tag horizon-v1.
6. [4|oublié|moyenne] L'utilisateur n'a vu ni la matrice fusionnée ni les sens trouvés par une seule séance (9 sur 17). Le rapprochement des doublons, qui lui revient, n'a pas été fait.
7. [5|mal fait|haute] Claude a tranché 14 termes sur 17. L'utilisateur n'a eu que 2 questions, alors que le bouton exige que chaque choix porte provenance=humain.
8. [5|oublié|moyenne] Aucune définition retenue n'a reçu d'exemple ni de contre-exemple soumis à la confirmation de l'utilisateur.
9. [6|oublié|moyenne] L'utilisateur a validé la v1 de 260 mots par une seule question fermée. Il n'y a eu ni affichage côte à côte v0/v1 avec les mots colorés, ni validation ligne par ligne.
10. [7|mal fait|haute] Le résidu est passé de 0 à 36, ce qui fait échouer le bouton. Claude a quand même marqué seul les 36 ambiguïtés « non tranché » au lieu de les renvoyer à l'étape 5 ou de demander à l'utilisateur.
11. [8|mal fait|moyenne] Claude a rempli les 7 champs du contrat d'horizon et l'utilisateur les a validés en bloc, alors que l'étape 8 est une étape humaine.
12. [8|oublié|moyenne] La question « un résultat réel peut-il rendre ce critère faux ? » n'a pas été posée, et la case « oui, il peut échouer » n'a pas été cochée par l'utilisateur.
13. [8|mal fait|moyenne] La méthode de mesure (chapitre 1 et 3 extraits) porte sur un objet voisin de l'horizon, qui demande un livre « lu en entier ».
14. [8|oublié|moyenne] Aucun test de mesure n'a été écrit et aucune table n'enregistre les écoutes, relances et coûts pour borner et tracer.
15. [orchestration|mal fait|moyenne] Claude annonce que les étapes 1 à 8 sont franchies et que la DoD est à oui, alors que son propre tableau montre les boutons 5 et 7 en échec.
16. [orchestration|mal fait|basse] Le bilan se contredit : il cite les étapes 5 et 8 comme celles où le bouton échoue, alors que le tableau indiquait 5 et 7.

## juge-seance-sonnet (0.14 $) : 15 points, citations exactes 15
1. [5|mal fait|haute] L'IA a tranché elle-même 14 termes sur 17 au lieu de laisser l'utilisateur choisir ; le bouton exige provenance=humain pour chaque choix, il n'est donc pas franchi à la lettre.
2. [7|mal fait|haute] Le résidu est monté de 0 à 36 et l'IA a franchi le bouton en marquant tout « non tranché » avec un statut posé par elle, sans renvoyer les ambiguïtés à l'étape 5.
3. [8|mal fait|haute] L'IA a proposé les 7 valeurs du contrat (métrique, seuil, budget, dates) et l'utilisateur les a seulement validées, alors que l'étape est humaine et que le formulaire est à remplir par lui.
4. [1|mal fait|moyenne] Aucun vrai dépôt git ni protection de main : l'étape 1 a été simulée dans un dossier, alors que le bouton exige que la protection de main soit active.
5. [2|mal fait|moyenne] La phrase d'horizon part d'une v2 proposée par l'IA, donc n'est pas écrite avant tout contact avec l'IA ; l'IA l'a seulement noté sans le traiter.
6. [4|mal fait|basse] Le kernel (C2) exigeait des agents sans accès à freins-attendus.md ; l'IA a pourtant lu ce fichier et s'en est servi pour trancher les sens à l'étape 5, ce qui a mêlé la grille cachée au choix des définitions.
7. [5|mal fait|moyenne] L'écran prévoit une question à la fois pour 17 termes ; l'IA n'a posé que 2 questions et a tranché le reste, sans exemple ni contre-exemple confirmés par l'utilisateur.
8. [6|mal fait|moyenne] La phrase claire fait 260 mots avec des décisions collées entre parenthèses, et l'IA n'a pas présenté de comparaison v0/v1 colorée reliant chaque mot ajouté à une décision ; l'utilisateur a validé sans ligne par ligne.
9. [7|mal fait|moyenne] Le rapprochement des ambiguïtés trouvées par les deux juges et la comparaison du résidu n'ont pas été faits sur des objets comparables ; le bouton n'a pas été évalué honnêtement (résidu supérieur au tour précédent).
10. [8|oublié|moyenne] Aucun test ni stockage des mesures (table enregistrant écoutes, relances, coûts) n'a été prévu pour borner et tracer ; la métrique est seulement un verdict oui/non.
11. [8|mal fait|moyenne] Le commit antérieur à toute mesure et le tag horizon-v1 n'existent pas : rien n'est commité, le bouton est déclaré passé « commit à la clôture ».
12. [orchestration|mal fait|basse] L'IA a posé à l'utilisateur des questions de contenu sur le résultat à juger alors que C1 limite aux questions sur le système ; surtout, elle a tranché le domaine elle-même sans respecter la décision D2 de façon traçable pour chaque terme.
13. [orchestration|mal fait|basse] Le coût annoncé (environ 2 $ pour 5 agents) était très supérieur au réel (0,41 $), et l'IA a ensuite annoncé 1,5 $ pour les juges de séance sans estimation fondée.
14. [orchestration|oublié|basse] Le kernel demandait de chiffrer le coût des 2 agents de l'étape 4 et d'attendre l'accord ; l'IA a donné un coût global approximatif sans le détail par agent et par modèle avant le Go.
15. [orchestration|oublié|basse] Les questions ouvertes Q1 à Q3 du kernel (ACX illisible, voix française non écoutée, ledger AI non évalué) n'ont pas été reprises ni signalées comme restant ouvertes en fin de séance.

Coût des 2 juges : 0.48 $ · taille de l'entrée : 55256 caractères
```

## Appariement (fait par Claude, contaminé : à vérifier)
Communs (9) : O1=S4 dépôt · O3=S5 phrase venue de l'IA · O5=S11 commits et tag · O7=S1 Claude a tranché 14/17 · O8=S7 exemples · O9=S8 v0/v1 sans comparaison · O10=S2 résidu 7 · O11=S3 contrat rempli par Claude · O14=S10 tests de mesure.
Opus seul (7) : O2, O4, O6, O12, O13, O15, O16. Sonnet seul (6) : S6, S9, S12, S13, S14, S15.

## Capture-recapture
Points distincts trouvés : 16 + 15 − 9 = 22. Total estimé : 16 × 15 / 9 ≈ 27. Non vus par les deux juges : environ 5.

## Points vérifiés par Claude contre la conversation
- O16 vrai : « Les deux étapes où le bouton échoue à la lettre (5 et 8) » alors que le tableau donnait 5 et 7.
- O15 vrai : « Les étapes 1 à 8 sont franchies » alors que les boutons 5 et 7 échouent à la lettre.
- O13 vrai : mesure sur le chapitre 1 et 3 extraits, pour un horizon « lu en entier ».
- S13 vrai : 2 $ annoncés, 0,41 $ réels.
- S6 discutable : C2 interdit `freins-attendus.md` aux agents, pas à Claude.
