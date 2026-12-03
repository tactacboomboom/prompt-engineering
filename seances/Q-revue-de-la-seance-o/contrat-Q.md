# Contrat de la séance Q (2026-12-03)

## Objet
Appliquer le protocole IA (`protocole/protocole-ia.md`, v0, étapes 0 à 10) au but `but.md` : la revue de la séance O. Demande de l'utilisateur : « on va appliquer le protocole. […] c'est le réel qui va nous faire progresser. Faire le travail in-line c'est devenu hasbeen. »

## Règles
- Rien en direct : la production passe par l'étape 7, après accord sur les agents (nombre et coût).
- Agents isolés : chaîne de dossiers vierges de P (`claude -p --disable-slash-commands`, lancé hors de `00_MES-PROJETS`) ; seul l'orchestrateur touche au projet. Pas d'outil Agent.
- Arrêts de l'humain : étapes 0, 2, 6, 9, 10, et désaccords des juges à l'étape 8. Une question à la fois, en clair.
- Commit de chaque étape avec accord. Logs publiés (décision de l'utilisateur sur Q2, 2026-12-03).
- Clôture décidée par l'utilisateur ; status bar relevée à chaque étape.
- Chaque production d'agent est jugée : verrou par script quand c'est possible, sinon juge isolé avec erreurs semées (clé dans la séance, invisible du juge) ; registre des verrous tenu ici, angles morts déclarés (demande de l'utilisateur, étape 1).
- Questions et textes d'agents présentés à l'utilisateur mot pour mot, jamais réécrits en ligne ; tout ajout de l'IA dans un fichier « mot pour mot » est marqué `[IA : …]`.
- `but.md` : seul l'utilisateur en écrit le texte ; l'IA ne propose pas de rédaction.
- Rangement : un dossier par étape (`etape<n>-<verbe>/`), `LISEZMOI.md` tenu à jour à chaque étape (demande de l'utilisateur après l'étape 3).

## Prochaine action (reprise après /clear)
Étape 4 (grille oui/non) sur les 59 critères de `etape3-nommer/selection.md`, avec la chaîne vierge : annoncer agents, nombre et coût avant de lancer ; grille répartie entre plusieurs juges (P6, une dizaine de critères chacun) ; format des citations à revoir (« » imbriqués du but).

## État
- Avant l'étape 0 : protocole rangé en v0 (`294c2d4`), demande de l'utilisateur (« c'est pas normal que le fichier ne soit pas rangé quelque part en v0 »).
- Étape 0 : faite, `but.md`. Écart au protocole : le texte du but a été proposé par l'IA, l'humain l'a repris (l'étape 0 dit que l'humain l'écrit).
  Status bar en fin d'étape 0 : « 🧠 41% (83k) … 💰 $1.07  ⏱ 30m · api 2m ».
- Étape 1 : faite. 2 agents isolés (chaîne vierge), même brief : Haiku 21 termes, 42 questions (0,01 $, 49 s) ; Opus 21 termes, 53 questions (0,35 $, 50 s). Écart au protocole : pas d'autre marque.
  Registre des verrous (demande de l'utilisateur : « si des producteurs ont travaillé, est-ce qu'il ne faut pas juger le travail ? ») :
  | Verrou | Type | Résultat |
  |---|---|---|
  | Citations exactes de `but.md` | script | 42/42 présentes |
  | Questions, jamais de réponses | juge Sonnet isolé (0,10 $, 12 s) | 0 défaut réel sur 95 lignes |
  | Ne rien choisir | même juge | 0 défaut réel |
  | Termes oubliés du but | aucun | angle mort déclaré |
  Mesure du juge : 3 erreurs semées (`etape1-eclater/cle-erreurs-semees-etape1.md`), 3 trouvées, 0 fausse alerte. Limite : les erreurs semées étaient grossières ; le juge n'est pas mesuré sur des fautes subtiles.
  Status bar en fin d'étape 1 : « 🧠 48% (96k) … 💰 $1.61  ⏱ 48m · api 4m ».
- Avant l'étape 2 : fusion (Sonnet isolé, 0,19 $, 46 s) : 95 questions → 68 à trancher, 1 écartée. Tri (Sonnet isolé, 0,11 $, 18 s) : 40 CHANGE, 28 DÉTAIL. Juge de la fusion et du tri (Sonnet isolé, 0,17 $, 31 s, sur demande de l'utilisateur : « ce qui vient d'être produit on a jugé le taf ? Les fuites ? »).
  | Verrou | Type | Résultat |
  |---|---|---|
  | Fusion : rien perdu, rien en double | script | 95/95, 0 doublon |
  | Fusion : pas de réponse, choix ni invention | juge | 0 défaut réel |
  | Fusion : origines sur la même ambiguïté | juge | 0 défaut réel |
  | Fusion : ambiguïtés identiques laissées séparées | aucun | angle mort (F1 et F2 vus à l'œil) |
  | Tri : chaque F classée une fois | script | 68/68 |
  | Tri : classement juste | juge | 6 désaccords : F1, F30, F50, F56, F57, F59 (DÉTAIL selon le tri, CHANGE selon le juge) |
  | Faits exacts dans les questions | aucun | angle mort : F1 dit « séance du 2026-12-03 » (O = 2026-12-02), né chez Haiku à l'étape 1, vu à l'œil |
  Mesure du juge : 3 erreurs semées (`etape2-preciser/cle-erreurs-semees-etape2.md`), 3 trouvées.
  Fuites de l'orchestrateur : brief de fusion sans verrou sur la taille (68 questions restent) ; lot 1 présenté à l'utilisateur réécrit in-line, sans juge (ajout du chemin du protocole, deux questions collées), retiré ; la seule question écartée l'a été sur la section « Origine » de `but.md`, écrite par l'IA et non par l'utilisateur.
  Désaccord tri / juge tranché par l'utilisateur : « b » (classement du tri gardé, 40 questions CHANGE).
- Étape 2 : réponses faites, `etape2-preciser/etape2-reponses.md` (40 questions CHANGE en 5 lots, mot pour mot ; 28 DÉTAIL non tranchées). Nouvelle version de `but.md` : pas encore écrite par l'utilisateur.
  Status bar en fin de réponses de l'étape 2 : « 🧠 64% (128k) … 💰 $2.91  ⏱ 2h39m · api 8m ».
- Fin de l'étape 2 : `but.md` v2. Écart à la règle « seul l'utilisateur écrit le but » : texte rédigé par l'IA à la demande de l'utilisateur (« fais le pour moi […] j'en ai marre »), F35, F38, F49 choisis par l'IA à sa demande ; validé par l'utilisateur. Cause probable : 40 questions en 1 h, charge trop lourde pour l'humain (fuite candidate pour la revue).
  Status bar en fin d'étape 2 (compteurs remis à zéro par le /clear) : « 🧠 32% (64k) … 💰 $0.71  ⏱ 12m · api 2m ».
- Étape 3 : agents isolés (chaîne vierge, `~/ateliers/Q-etape3*`), section « Origine » de `but.md` retirée de leur copie. Producteurs : Haiku 62 critères (0,02 $, 73 s), Opus 56 (0,29 $, 57 s). Sélecteur Sonnet : 57 retenus, 5 écartés (0,24 $, 44 s). Juge Sonnet (0,16 $, 24 s). Écart au protocole : pas d'autre marque.
  | Verrou | Type | Résultat |
  |---|---|---|
  | Citations exactes de `but.md` (producteurs) | script `scripts/verif_citations.py` | 118/118 |
  | Citations exactes (sélection) | même script | 57/57 |
  | Chaque candidat placé une fois | script `scripts/verif_selection.py` | 118/118, 0 inconnu |
  | Citation contient le nom, rien d'ajouté, origines cohérentes, écarts justes, couverture du but | juge | voir ci-dessous |
  Mesure du juge : 3 erreurs semées (`etape3-nommer/cle-erreurs-semees-etape3.md`), 3 trouvées ; son bloc R56 et « premier tour » en G5 découlent des erreurs semées (pas de fausse alerte).
  Défaut réel trouvé par le juge (G5) : « non vu » et « une fuite « non vue » compte » n'ont plus de critère ; leurs 3 candidats (A·C48, A·C56, B·C44) ont été écartés car leur citation est tronquée. Cause : le format `Citation : « … »` ne peut pas contenir de guillemets « » imbriqués, or le but en contient (brief de l'orchestrateur, né à l'étape 3).
  Vu par l'IA, non jugé : R1 et R2 citent l'en-tête de `but.md` (« Ne change pas pendant la boucle. », « L'IA n'y touche pas. »), règles sur le but et non sur le livrable ; 57 critères alors que le protocole (P6) plafonne une grille à une dizaine par juge.
  Décision de l'utilisateur : « oui » (R58 « non vu » et R59 « fuite non vue comme appui » remis dans `etape3-nommer/selection.md`, marqués `[IA : …]`, sans agent ; verrous relancés : 59/59 citations, 118/118 candidats) ; « ok pour les remarques » (R1, R2 gardés ; grille répartie entre plusieurs juges à l'étape 4).
  Status bar en fin d'étape 3 : « 🧠 55% (111k) … 💰 $2.41  ⏱ 2h59m · api 6m ».
  Remarque de l'utilisateur : « tu les doc que tu créé je ne sais ni où les consulter ni ils sont bien ranger par étape du protocole » (fuite candidate : production non rangée par étape, rien pour s'y retrouver).
