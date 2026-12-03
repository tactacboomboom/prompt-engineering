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

## Prochaine action (reprise après /clear) — périmée, voir la fin
Étape 6 (trancher) : 53 cas limites gardés (`etape5-attaquer/cas-limites.md` moins K2, K32, K36), trop pour l'utilisateur un par un. Proposer d'abord le regroupement : un agent isolé réduit les cas à des doutes généraux (pistes : les 7 groupes du G5 de `verdict-etape5-juge.md`), chaque doute posé en mots simples avec 2 ou 3 options, sans le vocabulaire R/Q/K ; annoncer nombre de questions attendu et coût avant de lancer. Décisions ajoutées à `but.md` comme jurisprudence (seul endroit où l'IA y écrit, après accord), grille figée et commitée.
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
- Étape 4 : `etape4-definir/`. Rédacteur Opus isolé : 59 questions, 8 lots de 10 au plus (0,33 $, ~60 s). Juge Sonnet isolé (0,15 $, 48 s). Écart au protocole : pas de contrôle de contradiction avec le CLAUDE.md (P7), déclaré avant de lancer. Les citations ne sont plus dans le format de sortie (le problème des « » imbriqués ne se pose pas).
  | Verrou | Type | Résultat |
  |---|---|---|
  | Une question par critère, numéros, forme fermée, « ? », preuve, lots ≤ 10 | script `scripts/verif_grille.py` | 59/59 ; 1 alerte (Q22, « ou » d'énumération) fausse |
  | Même chose que le critère, pas d'ajout, une seule chose, preuve suffisante, doublons | juge | voir ci-dessous |
  Mesure du juge : 3 erreurs semées (`etape4-definir/cle-erreurs-semees-etape4.md`), 3 trouvées ; en G5 il voit le doublon semé Q46/Q47 mais pas Q40/Q41 (Q40 déjà signalée en G1).
  Défauts réels signalés par le juge : Q1 (la preuve, un but cité dans le livrable, ne montre pas que `but.md` est resté inchangé) et Q2 (porte sur le livrable, alors que R2 interdit à l'IA de modifier le but). Les deux viennent de R1 et R2, l'en-tête de `but.md` (remarque de l'IA à l'étape 3).
  Vu par l'IA : `but.md` a été modifié par l'IA en v2, à la demande de l'utilisateur ; R1 et R2 seraient donc déjà « non » si on les lit comme des règles sur le fichier.
  Décision de l'utilisateur : « Q1 oui », et pour Q2 « Je sais pas frère choisi » ; choix de l'IA : même traitement. Q1 et Q2 sortent de la grille des juges (57 questions restent), marquées `[IA : …]` dans `grille.md`.
  | Verrou | Type | Résultat |
  |---|---|---|
  | `but.md` ne change qu'aux étapes 0 et 2 (Q1), qui le modifie (Q2) | git : `git log --follow --format="%h %ad %s" -- seances/Q-revue-de-la-seance-o/but.md` | 2 commits : `dc51fe2` (étape 0), `25f1a59` (fin d'étape 2, IA à la demande de l'utilisateur) ; à relancer à l'étape 8 |
  Fuite candidate : Q2 jugée « compliquée » par l'utilisateur ; une question de décision posée avec le vocabulaire de la grille (R, Q) au lieu de mots simples.
  Status bar en fin d'étape 4 : « 🧠 69% (138k) … 💰 $3.58  ⏱ 2h24m · api 9m ».
- Étape 5 : `etape5-attaquer/`. Attaquant Opus isolé : 56 cas pour 57 questions (0,47 $, 117 s) ; consigne « seulement si le doute est réel » peu suivie. Juge Sonnet isolé (0,16 $, 32 s). Écart au protocole : pas d'autre marque. Q1 et Q2 retirées de la grille donnée à l'agent.
  | Verrou | Type | Résultat |
  |---|---|---|
  | Chaque cas vise une question de la grille, au plus un par question, trois champs | script `scripts/verif_cas.py` | 56/56, 0 défaut |
  | Concret, deux lectures plausibles sans exigence ajoutée, neutre, doute réel, doublons | juge | voir ci-dessous |
  Mesure du juge : 3 erreurs semées (`etape5-attaquer/cle-erreurs-semees-etape5.md`), 3 trouvées.
  Cas écartés par le juge (défauts réels) : K2 et K32 (lecture « non » appuyée sur une exigence absente du but), K36 (doute sans effet sur la réponse). Restent 53 cas ; le juge en regroupe 18 en 7 doutes communs (G5).
  Status bar en fin d'étape 5 : « 🧠 75% (149k) … 💰 $4.13  ⏱ 3h34m · api 11m ».
- Étape 6 : `etape6-trancher/`. Regroupeur Opus isolé : 53 cas → 10 doutes, 1 isolé (0,45 $, 85 s). Juge Sonnet (0,17 $, 30 s). Doute 1 corrigé sur décision de l'utilisateur (« ok »), marqué `[IA : …]`.
  | Verrou | Type | Résultat |
  |---|---|---|
  | Chaque cas placé une fois, ≤ 10 doutes, champs, pas de code R/Q/K | script `scripts/verif_doutes.py` | 53/53, 10 doutes, 0 défaut |
  | Cas bien rattachés, options fidèles, neutralité, compréhensible | juge | 3/3 erreurs semées trouvées ; défauts réels : D1 (corrigé), D4 et D10 (jugés discutables, gardés) |
  Écart majeur au protocole : l'étape 6 est une étape humaine. Après le doute 1 posé, l'utilisateur : « J'en peux plus frère termine toutes les étapes sans moi. Fais au mieux, mets des juges, challenge le tout essaye de répondre au mieux. J'ai plus aucune attention là. » Fuite candidate : P22 (part humaine sautée), comme en O.
  Tranché par l'IA : 2 trancheurs isolés (Opus 0,71 $, 171 s ; Sonnet 0,25 $, 66 s), d'accord sur 6 doutes ; Sonnet a inventé une option « C » sur 4 doutes. Arbitre Opus isolé (0,57 $, 99 s) : 11 règles, 7 désaccords tranchés. Juge Sonnet de la jurisprudence (0,17 $, 35 s).
  | Verrou | Type | Résultat |
  |---|---|---|
  | Citations exactes du but (trancheurs, arbitre) | script `scripts/verif_citations.py` | 22/22, 11/11 |
  | Pas d'exigence ajoutée, cohérence avec les cas, citation qui appuie, compatibilité | juge | 3/3 erreurs semées trouvées, 0 défaut réel |
  Jurisprudence J1 à J11 ajoutée à `but.md` (seule écriture de l'IA dans le but, à la demande de l'utilisateur). Grille figée : `etape6-trancher/grille-figee.md` (57 questions) ; empreintes SHA-256 dans `etape6-trancher/empreintes.txt` (fichiers en CRLF sur la machine).
  Status bar : non relevée (utilisateur absent).
- Étape 7 (en cours) : `etape7-executer/`. Sources de O extraites par `scripts/extraire_log.py` (transcript horodaté, usage par appel, 21 sous-agents, coût de session ; copie mise en forme, sans analyse). Détection par script : agent Sonnet isolé, écrit et lance `detect_fuites.py` (0,64 $, 100 s) : 153 détections, 33 règles ; relancé par l'orchestrateur, sortie identique. Producteur Opus isolé, phase 1 sans voir le script : 69 fuites (`fuites-ia.md`, 3,10 $, 453 s) ; phase 2 (fusion et livrable) par reprise de la même session.
  Dépassement de coût : 5 à 7 $ annoncés pour les étapes 6 à 10 ; 6 $ dépensés à la fin de la phase 1 ; nouvelle estimation 10 à 12 $, acceptée par l'utilisateur (« 2 a », 4 juges gardés).
  Fuite vue par l'utilisateur (« chaque fois qu'on lance un agent et que je te laisse écrire le prompt. Il faudrait relancer le protocole IA pour eclater preciser nommer definir […] l'ia orchestre les autres avec ses propres mots […] je ne sais pas ce qui a été fait ou pris en compte […] C'est fractale tout ce bordel ! ») : les briefs écrits par l'orchestrateur sont des petits buts qui ne passent par aucune étape du protocole ni aucun juge. Exemple : brief des trancheurs de l'étape 6, critère « choisis celle qui protège le mieux la vérifiabilité », ajouté par l'IA, a pesé sur la jurisprudence. Correctif proposé (non appliqué, décision de l'utilisateur « 1 a » : finir l'étape 7 telle quelle) : gabarit de brief fixe validé une fois, brief = citations du but + fichiers, ajouts de l'orchestrateur listés en clair à part, juge « brief contre but ».
  Fin de l'étape 7 : phase 2 du producteur, 8,63 $ (1 241 s) ; livrable `etape7-executer/revue-O.md` (613 lignes). Budget de 10 à 12 $ dépassé (15 $) : arrêt, options présentées ; décision de l'utilisateur « B » (4 juges avec les traces). `fuites-script.md` contient des données privées (e-mail, chemins, noms du vault) : gardé hors de git.
- Étape 8 : `etape8-juger/`. 4 juges isolés (Opus et Sonnet × 2 moitiés de grille ; 3,84 $). Ajouts de l'orchestrateur listés dans `ajouts-orchestrateur-etape8.md`. Citations 114/114 ; accord 54/57, kappa 0,74 ; désaccords Q27, Q29, Q33 tranchés par l'orchestrateur (`arbitrage-desaccords.md`) : 49 oui, 8 non. Angle mort : pas d'erreurs semées pour ces juges.
- Étape 9 : `etape9-reel/`. Attendu écrit par l'IA avant le tirage ; tirage par `scripts/tirage.py` (graine = empreinte du livrable ; script corrigé après un premier tirage, même graine) ; vérification par un agent Sonnet isolé (0,62 $) : 7 exacts, 2 faux, nés de `scripts/extraire_log.py` (marqueur de troncature compté comme texte).
- Étape 10 : `etape10-boucler/rapport.md`, écrit par l'IA sans agent. Coût des étapes 6 à 10 : 19,15 $.
  Remarques de l'utilisateur : « il m'épuise plus que avant de l'utiliser et avec mon ancienne façon de fonçer » ; « si tu lance un prompt à un agent tu auras toi même choisi les mots […] qui l'aura éclaté, précisé, nommé, défini, attaqué, tranché ? […] C'est ça le problème. »

## Prochaine action
Point final avec l'utilisateur : quand utiliser le protocole, comment couper la fractale des briefs (gabarit fixe, ajouts listés, attaque du brief). Puis clôture (/goedel, ledger) si l'utilisateur la décide.

