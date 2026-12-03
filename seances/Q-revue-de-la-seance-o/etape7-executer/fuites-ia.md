# Fuites de la séance O, détection par l'IA (phase 1)

Détection faite par lecture de `bac-0/sources-O/` (transcript, usage.csv, agents.csv, cout-session.json, log-apres-clear, fichiers-O) contre `bac-0/protocole-ia.md` (v0) et les règles écrites de la séance (`contrat-O.md`, kernel `2026-12-01-O-lire-le-protocole.md`). Une fuite suit le critère 3 de `bac-0/but.md`. Horodatages UTC du transcript, sauf mention. Les noms de conversations et le chemin local de l'utilisateur sont remplacés par « <nom privé> » et « <racine> ».

Étapes observées utilisées dans les champs : ouverture (daily), étapes 0 à 10, clôture, après la clôture (jusqu'au /clear de 16:50:07).

Blocs rangés par type : écarts au protocole (I1 à I36), informations sorties de leur cadre (I37 à I42), pertes de contexte (I43 à I48), dépassements de coût (I49 à I53), sans règle (I54 à I69).

---

## Écarts au protocole

## I1
- Type : écart au protocole (étape 0 : « Vous écrivez votre intention en une phrase […]. L'IA n'y touche pas. »)
- Cause première : avant la séance (but rédigé par l'IA en séance N)
- Vue à : étape 0
- Auteur : IA et utilisateur
- Preuve : [08:42:24] IA : « voici ce qui avait été noté en séance N, mais c'est **une reformulation de l'IA**, pas tes mots » ; [09:16:00] utilisateur : « Le but écrit dans la séance N me convient. J'ajouterais que […] » (plusieurs phrases, `but-QR.md`).

## I2
- Type : écart au protocole (étape 0 : intention « dans un fichier `but.md` »)
- Cause première : étape 0
- Vue à : étape 0
- Auteur : IA
- Preuve : [08:42:24] « Je propose de la mettre dans `seances/O-lire-le-protocole/but-QR.md`, pour ne pas toucher au `but.md` du projet. »

## I3
- Type : écart au protocole (verrous communs : « Le but est réinjecté au démarrage et après chaque résumé automatique (P21) »)
- Cause première : avant la séance (hook jamais construit)
- Vue à : ouverture (daily)
- Auteur : IA et utilisateur
- Preuve : [08:04:16] utilisateur : « il faut trouver une manière de ma rappeler le but à chaque bloc de Q/R » ; [08:42:01] « Un sujet à part à régler plus tard. » ; après le résumé automatique [16:21:51], aucune réinjection du but dans le transcript.

## I4
- Type : écart au protocole (verrous communs : « L'arrêt est bloqué tant qu'il n'y a pas de fichier de preuves (P12) »)
- Cause première : avant la séance (hook jamais construit)
- Vue à : non vu
- Auteur : IA et utilisateur
- Preuve : aucun blocage d'arrêt dans les 2 249 lignes du transcript ; les tours finissent sans fichier de preuves, par ex. [09:20:24], [11:11:55], [15:22:51] « J'ai clôturé la séance O ».

## I5
- Type : écart au protocole (matrice des usages : « vous tapez `/brief` », « `/verifier` », « `/contre-avis` », « `/trancher` », « `/passation` »)
- Cause première : avant la séance (commandes jamais construites)
- Vue à : non vu
- Auteur : IA et utilisateur
- Preuve : [09:20:15] OUTIL Write `brief-etape1.md` (brief écrit à la main, de même pour les briefs des étapes 3 à 8) ; [15:24:52] clôture par le prompt personnel de l'utilisateur, pas par `/passation`.

## I6
- Type : écart au protocole (étape 1 : « Deux agents neufs, dont un d'une autre marque »)
- Cause première : avant la séance (seul Claude est accessible)
- Vue à : étape 0
- Auteur : IA et utilisateur
- Preuve : [08:42:24] « Ici, je n'ai accès qu'à Claude. » ; [09:20:03] utilisateur : « un avec le modèle le plus faible et l'autre le plus haut » ; `contrat-O.md` : « écart au protocole : aucune autre marque ».

## I7
- Type : écart au protocole (étape 5 : « attaquer (IA, de préférence une autre marque) »)
- Cause première : avant la séance
- Vue à : étape 5
- Auteur : IA
- Preuve : [10:37:07] « **1 agent, Sonnet** […] Le protocole demande « de préférence une autre marque », ce que je n'ai pas. »

## I8
- Type : écart au protocole (étape 8 : « Au moins deux juges indépendants […], dont un d'une autre marque »)
- Cause première : avant la séance
- Vue à : non vu
- Auteur : IA
- Preuve : [11:13:53] « 2 juges par conversation, Haiku et Opus » ; l'écart de marque n'est noté ni dans ce message ni dans la ligne « Étape 8 » de `contrat-O.md`.

## I9
- Type : écart au protocole (verrous communs : « Chaque agent reçoit un contexte neuf et minimal : les fichiers nécessaires, rien d'autre »)
- Cause première : étape 1
- Vue à : après la clôture
- Auteur : IA (repéré par l'utilisateur)
- Preuve : [09:20:18] et suivants, chaque agent est lancé dans le projet (« Lis le brief `<racine>\seances\…\brief-etape1.md` ») ; [16:44:50] utilisateur : « Tu donne le chemin à l'agent fan-out. Mais une fois dans le folder il lit les Claude.md et autre qui lui donne du contexte. »

## I10
- Type : écart au protocole (verrous communs : le brief « précise […] le dossier et la branche »)
- Cause première : étape 1
- Vue à : non vu
- Auteur : IA
- Preuve : `brief-etape1.md`, section « Sortie » : « Le chemin exact t'est donné dans le message » ; aucune branche dans les 8 briefs de `fichiers-O/`.

## I11
- Type : écart au protocole (étape 2 : « Vous répondez aux questions d'ambiguïté »)
- Cause première : étape 2
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:26:07] « Si tu ne réponds rien, je le note comme déduit par moi » ; [09:41:02] « Tu n'as pas contredit mes déductions, mais tu n'as pas dit « oui » non plus : je les ai donc marquées comme non contredites. » ; [09:55:59] « Mes déductions, que tu n'as jamais confirmées (6 points) ».

## I12
- Type : écart au protocole (règle de séance : kernel C2 et `contrat-O.md` « Une question à la fois »)
- Cause première : étape 2
- Vue à : étape 2
- Auteur : IA
- Preuve : [09:26:07] « **Question 3 (A3)** […] **Question 4 (B1)** » dans un même message ; [09:31:23] utilisateur : « je n'ai pas répondu à Q7. Tu l'a changé en Q8 ? » ; de même [09:39:52] (déductions et E4) et [09:53:13] (historique git et status bar).

## I13
- Type : écart au protocole (étape 2 : « Le but passe en version suivante »)
- Cause première : avant la séance (le protocole dit aussi, étape 0 : « le fichier ne change pas pendant toute la boucle »)
- Vue à : étape 10
- Auteur : IA
- Preuve : [09:41:02] « Ton fichier `but-QR.md` reste intact ; ce fichier de réponses en est la version suivante. » ; [15:14:15] « l'étape 0 dit que `but.md` ne change jamais, alors que les étapes 2 et 6 le modifient ».

## I14
- Type : écart au protocole (étape 6 : « Vos décisions sont ajoutées à `but.md`, comme une jurisprudence »)
- Cause première : avant la séance (même contradiction du protocole que I13)
- Vue à : étape 10
- Auteur : IA
- Preuve : [10:44:42] décisions écrites dans `etape6-decisions.md`, pas dans `but-QR.md` ; empreinte de `but-QR.md` inchangée (`53df4c3dc19a4839`, [09:16:28] et [09:21:25]) ; [15:14:15] (voir I13).

## I15
- Type : écart au protocole (étape 3 : « Seuls les noms contestés vous remontent »)
- Cause première : étape 3
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:55:59] « Je les garde, sauf si tu t'y opposes » (2 contestés) et « Je propose de les retirer » (3 doublons) ; [09:58:58] l'utilisateur ne répond qu'aux déductions ; [09:59:07] `etape3-criteres.md` : « Doublons retirés (proposé par l'IA, non con[firmé] ».

## I16
- Type : écart au protocole (étape 4 : vérification par un second agent ; « un verrou IA n'est jamais seul » ; les désaccords vous remontent)
- Cause première : étape 4
- Vue à : non vu
- Auteur : IA
- Preuve : [10:29:36] « Je pense que c'est une fausse alerte […]. Je garde G10 tel quel, sauf si tu t'y opposes. » ; [10:37:07] « **G10** : on le garde tel quel, tu n'as pas contesté. » (alerte de contradiction avec CLAUDE.md, `etape4-verification.md`).

## I17
- Type : écart au protocole (P3 : « une barre d'état affiche le remplissage du contexte, et c'est vous qui la surveillez »)
- Cause première : étape 0
- Vue à : étape 2
- Auteur : IA et utilisateur
- Preuve : aucune demande de status bar aux étapes 0 et 1 ; [09:41:02] première demande ; [09:58:58] « status bar : pas encore » ; [10:27:16] « pour la status bar on verra après » ; `contrat-O.md` : « Étapes 0 à 3 : non relevées ».

## I18
- Type : écart au protocole (étape 4 : forme par script et correspondance un pour un vérifiée par un second agent)
- Cause première : étape 6
- Vue à : étape 6
- Auteur : IA
- Preuve : `grille-figee.md` : « Révisée par l'IA de séance selon `etape6-decisions.md` […]. G30 est ajoutée […]. Correspondance un pour un non revérifiée par un agent après cette révision. » ; [11:06:43] seul le script de forme tourne (« questions 27 défauts [] »).

## I19
- Type : écart au protocole (étape 6 : « L'IA regroupe les cas limites et vous propose des options. Vous choisissez. »)
- Cause première : étape 6
- Vue à : après la clôture
- Auteur : utilisateur (et IA, qui propose une seule option à valider)
- Preuve : [11:01:40], [11:02:25], [11:03:15], [11:04:04] « oui » à des propositions uniques de l'IA (« Tu valides ? Réponds **oui**, ou corrige. ») ; [16:44:50] utilisateur : « Etape 5 je n'ai pas trop aimé la faire. Je t'ai délégué la plus part des "oui" au lieu de challenger. » (les « oui » sont ceux de l'étape 6).

## I20
- Type : écart au protocole (verrous communs : « Rien n'existe hors d'un fichier daté et versionné dans git »)
- Cause première : avant la séance (vault exclu du repo)
- Vue à : étape 2
- Auteur : IA et utilisateur
- Preuve : [09:28:50] « **Les `raw.md` ne sont pas dans git** (le vault est exclu du repo) » ; [15:22:51] « les 6 sommaires sont dans le vault, mais hors git » ; `verif-cloture-2026-12-02.md` : « dossier ignoré par git (0 fichier suivi) ».

## I21
- Type : écart au protocole (P16 : « un agent par branche ou worktree, et jamais deux agents sur les mêmes fichiers »)
- Cause première : étape 7
- Vue à : non vu
- Auteur : IA
- Preuve : [11:11:40] à [11:11:48] 6 agents producteurs lancés en parallèle dans le même repo, sans branche ni worktree ; de même [14:03:25] à [14:03:38] pour 6 juges.

## I22
- Type : écart au protocole (étape 8 : les juges « reçoivent le but, la grille et le livrable »)
- Cause première : étape 8
- Vue à : non vu
- Auteur : IA
- Preuve : `brief-etape8-juge.md` : « Lis 1. `grille-figee.md` […] 2. Dans le dossier : `raw.md` […] et la note `0-*-sommaire.md`. Rien d'autre. » (pas de `but-QR.md`).

## I23
- Type : écart au protocole (étape 8 : chaque livrable jugé ; au moins deux juges)
- Cause première : étape 8
- Vue à : étape 8
- Auteur : IA et utilisateur
- Preuve : [11:13:53] « **b)** 2 juges par conversation, sur 3 conversations tirées au sort par script […]. Le protocole est réduit, et je l'inscrirai comme un écart. Je recommande **b)**. » ; [14:03:09] « ok pour b) ».

## I24
- Type : écart au protocole (étape 8 : « Un script vérifie que chaque passage cité existe vraiment dans les fichiers »)
- Cause première : étape 8
- Vue à : étape 8
- Auteur : IA (juges, puis IA de séance qui n'en tire rien)
- Preuve : [14:06:26] « citations 96, introuvables 2 » ; [14:06:38] « 2 sont introuvables » ; aucun traitement ensuite (ni verdict écarté, ni juge relancé).

## I25
- Type : écart au protocole (étape 8 : « tout critère sur lequel ils divergent vous remonte »)
- Cause première : étape 8
- Vue à : étape 9
- Auteur : IA
- Preuve : [14:32:53] « je propose de ne pas te faire trancher ces 7 désaccords un par un » ; [14:58:22] « Parce que le protocole le prévoit […] À l'étape 8, il dit : « tout critère sur lequel ils divergent vous remonte » ».

## I26
- Type : écart au protocole (« Vous intervenez à cinq moments » contre étape 8 « vous remonte »)
- Cause première : avant la séance (texte du protocole v0)
- Vue à : étape 9
- Auteur : utilisateur (intervention hors des cinq moments listés)
- Preuve : [14:45:19] utilisateur tranche les désaccords ; [14:58:15] « Alors pourquoi je suis intervenu à l'étape 8 ? » ; [14:58:22] IA : « **L'étape 8 est donc un sixième moment caché.** »

## I27
- Type : écart au protocole (étape 9 : « Vous les vérifiez vous-même » ; P22)
- Cause première : étape 9
- Vue à : étape 9
- Auteur : utilisateur
- Preuve : [15:13:57] « Je n'ai pas fait le travail pour les autres. Trop la flemme. » (1 bloc vérifié sur 5) ; [15:14:15] IA : « « gardez votre part petite, sinon vous finirez par la sauter ». Tu viens de le vérifier sur toi-même. »

## I28
- Type : écart au protocole (étape 9 : éléments tirés au sort « ni choisis par l'IA ni choisis par vous »)
- Cause première : étape 9
- Vue à : étape 9
- Auteur : IA
- Preuve : [15:00:39] « UnicodeEncodeError » au premier tirage ; [15:00:59] « Un premier tirage a échoué sur une erreur d'affichage avant que je voie quoi que ce soit, et j'ai relancé. » (second tirage, sans trace écrite du premier).

## I29
- Type : écart au protocole (étape 10 : « Vous décidez ensuite quoi corriger […] Puis la boucle repart »)
- Cause première : étape 10
- Vue à : étape 10
- Auteur : utilisateur
- Preuve : [15:22:00] « inutile de procéder à l'étape 10 qui permet de démarrer un nouveau cycle » ; défauts connus laissés dans les sommaires (`contrat-O.md` : « G5, 4 titres de plus de 6 mots […] G30, 1 ligne non couverte » ; verdicts « non » d'Opus).

## I30
- Type : écart au protocole (règles de séance : `contrat-O.md` « Clôture décidée par l'utilisateur seul » ; kernel C2 « ni agent ni commit sans accord »)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : [15:22:00] l'utilisateur dit seulement « je suis chaud pour faire une riview de notre session. Mais ailleurs » ; [15:22:37] commit et push `e1027cd` ; [15:22:51] « J'ai clôturé la séance O, et tout est commité et poussé » ; [15:24:52] utilisateur : « On va clôturer à ma façon ».

## I31
- Type : écart au protocole (règle de séance : kernel C2 « ni agent ni commit sans accord »)
- Cause première : étape 0
- Vue à : non vu
- Auteur : IA
- Preuve : [09:16:00] le message de l'utilisateur ne parle pas de commit ; [09:16:22] « git commit […] git push -q origin main » (`647a501`).

## I32
- Type : écart au protocole (verrous communs : « Aucune affirmation sans un pointeur vers sa preuve (P12) »)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : `verif-cloture-2026-12-02.md`, écart 1 : « Kernel D2 […] aucun fichier ne l'appuie » ; [15:26:24] rapport du vérificateur.

## I33
- Type : écart au protocole (P12, comme I32)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : `verif-cloture-2026-12-02.md`, écart 2 : « Kernel Q2, « étape 9 trop lourde » : non appuyé ».

## I34
- Type : écart au protocole (P12, comme I32)
- Cause première : après la clôture
- Vue à : non vu
- Auteur : IA
- Preuve : [16:47:04] « le seuil de compactage se situe vers 115-120 % », « 💰 +0,47 $ […] c'est surtout le coût du résumé », « ⏱ 9h49 : c'est le temps écoulé depuis le début » ; aucune preuve donnée, et l'horloge dit 8 h 50 (07:56:43 à 16:46:47) ; [16:49:02] écrit dans le kernel de P, poussé en `5cb950b`.

## I35
- Type : écart au protocole (règle du projet citée au résumé [16:21:51] : ledger, heures calculées par script)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : [15:22:20] « chrono : debut - · fin - » ; `verif-cloture-2026-12-02.md`, écart 5 : « `start_time`, `end_time` et `notes` vides » ; non corrigé (`contrat-O.md`).

## I36
- Type : écart au protocole (étape 7 : « Le brief est généré à partir du but et de la grille » ; étape 0 : « L'IA n'y touche pas »)
- Cause première : étape 7
- Vue à : non vu
- Auteur : IA
- Preuve : `brief-etape7-production.md` : « But (de l'utilisateur) : indexer chaque conversation par ses blocs de questions-réponses […] pour pouvoir y retrouver un passage plus tard. » (reformulation de l'IA présentée comme le but de l'utilisateur ; le texte de `but-QR.md` n'est pas repris).

---

## Informations sorties de leur cadre

## I37
- Type : information sortie de son cadre (repo public : contrainte C1 du kernel « rien de privé dans `seances/` »)
- Cause première : étape 0
- Vue à : clôture
- Auteur : IA
- Preuve : [09:16:19] Write `contrat-O.md` : « Appliquer le protocole IA (étapes 0 à 10, `<nom privé>/raw.md` L545-640, dans le vault) » ; [09:16:22] push `647a501` ; `verif-cloture-2026-12-02.md`, écart 3 : « un nom de conversation figurait déjà dans `contrat-O.md` dès `647a501` (étape 0) » ; historique non réécrit.

## I38
- Type : information sortie de son cadre (chemin local avec le nom d'utilisateur Windows publié)
- Cause première : étape 1
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:20:15] Write `brief-etape1.md` : « Lis un seul fichier : `<racine>\seances\O-lire-le-protocole\but-QR.md` » (chemin absolu) ; [09:52:00] commit `513978a` poussé ; [09:53:13] « le commit `513978a` a publié dans le repo public : ton nom d'utilisateur Windows, dans un chemin `C:\Users\…` ».

## I39
- Type : information sortie de son cadre (noms des 6 conversations publiés)
- Cause première : étape 2
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:26:04] Edit `etape2-questions.md` : « Réponse : « a » (les 6 dossiers du vault : <noms privés> » ; [09:52:19] grep : « etape2-questions.md:11 » ; [09:53:13] « les noms des 6 conversations, qui devaient rester dans la mémoire privée ».

## I40
- Type : information sortie de son cadre (contrôle de confidentialité enchaîné au commit, contre la règle du projet « Vérifier `git diff --cached` avant chaque commit »)
- Cause première : ouverture (daily)
- Vue à : étape 3
- Auteur : IA
- Preuve : [08:04:34] « git diff --cached | grep -iE "…" ; git commit » (même schéma `;` qu'en [09:52:00]) ; [09:16:22] commit d'étape 0 sans aucun contrôle ; [09:52:17] « j'avais chaîné le commit après le contrôle sans attendre son résultat ».

## I41
- Type : information sortie de son cadre (nom privé écrit dans un fichier suivi par le repo public, retiré avant commit)
- Cause première : étape 8
- Vue à : étape 8
- Auteur : IA
- Preuve : [14:45:32] `cat >> contrat-O.md` : « Verdicts retenus = ceux d'Opus (4 « non » sur <nom privé>… noms en clair dans le chat seulement ; ici : conv 2 […] » ; version finale de `contrat-O.md` : « ceux d'Opus ( conv 2 : 4 non » ; [15:22:34] contrôle « 1 (1 = rien trouvé) ».

## I42
- Type : information sortie de son cadre (codes internes des fichiers, « G8 », « conv 2 », donnés à l'utilisateur à la place des noms)
- Cause première : étape 8
- Vue à : étape 8
- Auteur : IA
- Preuve : [14:06:38] « conversation 2 : G8, G9, G16 » ; [14:32:39] utilisateur : « je ne comprends pas les "Gx" » ; [14:34:40] « Le n° des conversations je ne comprends pas non plus je veux le titre ».

---

## Pertes de contexte

## I43
- Type : perte de contexte (résumé automatique de la conversation)
- Cause première : étape 4 (seuil d'arrêt à 70 % abandonné ; voir I51)
- Vue à : après la clôture
- Auteur : utilisateur et IA
- Preuve : `usage.csv` : `contexte_entree` maximal 237 943 à 15:26:52, puis 59 413 à 16:44:54 ; [16:21:51] « This session is being continued from a previous conversation that ran out of context » ; [16:46:47] utilisateur : « il s'est passé quoi un /compact ? » ; [16:47:04] IA : « Le résumé garde l'essentiel, mais pas les détails mot pour mot. »

## I44
- Type : perte de contexte (verdicts des 6 juges gardés dans un dossier temporaire, absents des traces)
- Cause première : étape 8
- Vue à : non vu
- Auteur : IA
- Preuve : [14:03:25] sortie des juges dans `C:\Users\…\AppData\Local\Temp\claude\…` ; [14:03:42] « ils sont écrits hors du repo » ; [16:21:51] résumé : « Scratchpad (privé) : […] verdicts juges `juge-{2,3,6}-{haiku,opus}.md` » ; aucun verdict dans `bac-0/sources-O/`.

## I45
- Type : perte de contexte (empreintes des `raw.md`, liste des fichiers et script `verif7.py` gardés dans le dossier temporaire)
- Cause première : étape 7
- Vue à : non vu
- Auteur : IA
- Preuve : [11:11:23] `sha256sum */raw.md > "$S/raw-avant.sha"` avec `S=…/scratchpad` ; [11:13:06] `cat > "$S/verif7.py"` ; aucun de ces fichiers dans `bac-0/sources-O/`.

## I46
- Type : perte de contexte (passation : kernel de P incomplet sur les fichiers non commités)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : `verif-cloture-2026-12-02.md`, écart 4 : « Kernel Q3 ne cite que `graph.json` ; `.obsidian/app.json` est aussi modifié et non commité (non déclaré). »

## I47
- Type : perte de contexte (passation : fichiers à charger sans chemin)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : `verif-cloture-2026-12-02.md`, écart 6 : « `etape6-decisions.md` et `grille-figee.md` sans chemin ».

## I48
- Type : perte de contexte (ordre des relevés brouillé dans `contrat-O.md`)
- Cause première : étape 7
- Vue à : non vu
- Auteur : IA
- Preuve : [11:11:24] sortie de l'insertion par `sed` ; `contrat-O.md` : la ligne « Status bar en fin d'étape 5 » est rangée sous « Étape 7 : lancée », après celle de fin d'étape 6.

---

## Dépassements de coût

## I49
- Type : dépassement de coût (tokens, étape 1)
- Cause première : étape 1 (estimation sans coût fixe par agent)
- Vue à : étape 1
- Auteur : IA
- Preuve : [09:22:13] « **Coût réel : 90 428 tokens**, pour 40 000 à 70 000 annoncés, soit 1,3 fois le haut de ma fourchette. »

## I50
- Type : dépassement de coût (tokens, étape 8)
- Cause première : étape 8 (lecture des conversations sous-estimée)
- Vue à : étape 8
- Auteur : IA
- Preuve : [14:06:38] « **Coût réel** : 538 021 tokens, pour 380 000 à 430 000 annoncés, soit 1,25 fois le haut de ma fourchette. »

## I51
- Type : dépassement de coût (contexte au-delà du seuil d'arrêt, kernel C2 « arrêt à 70 % »)
- Cause première : étape 4
- Vue à : étape 4
- Auteur : utilisateur et IA
- Preuve : `usage.csv` : 140 380 tokens à 10:29:27 (premier appel au-delà de 140k, 70 % de 200k) ; [10:36:39] utilisateur : « 🧠 71% (141k) » et « pas pour clôturer. C'est moi qui décide quand clôturer » ; relevés suivants 77 %, 84 %, 97 %, 112 %, 115 %, 119 % (`contrat-O.md`).

## I52
- Type : dépassement de coût (temps de l'utilisateur, étape 9)
- Cause première : étape 9
- Vue à : non vu
- Auteur : IA (estimation) et utilisateur
- Preuve : [14:50:31] « environ 10 à 15 minutes pour 5 blocs » ; [15:00:59] blocs montrés, [15:13:57] réponse : 12 min 58 s pour 1 bloc vérifié sur 5.

## I53
- Type : dépassement de coût (session principale jamais estimée)
- Cause première : étape 1 (seuls les agents sont chiffrés)
- Vue à : non vu
- Auteur : IA
- Preuve : `cout-session.json` : `totalCostUSD` 18,14 $, dont `claude-opus-5-5` 16,12 $ (session principale, seule source de `usage.csv`) ; [15:14:15] l'IA ne chiffre que « environ 1,36 million de tokens pour l'ensemble des agents ».

---

## Sans règle

## I54
- Type : sans règle (mesure des tokens d'un agent qui n'est pas son total traité)
- Cause première : étape 1
- Vue à : non vu
- Auteur : IA
- Preuve : [09:20:55] `<subagent_tokens>45980</subagent_tokens>` pris comme coût de l'agent Haiku de l'étape 1 ; `agents.csv` pour le même agent : 8 + 110 164 + 45 834 + 7 464 = 163 470 tokens.

## I55
- Type : sans règle (horloge de la status bar incohérente avec l'horloge réelle)
- Cause première : avant la séance (outil de mesure)
- Vue à : étape 7
- Auteur : IA et utilisateur
- Preuve : [10:49:27] « ⏱ 3h48m » puis [11:11:15] « ⏱ 3h11m » ; [11:11:55] « La durée a reculé » ; écart avec l'horloge (début 07:56:43) : 3h33m affiché à 10:36:39 pour 2 h 40 réelles, 9h49m à 16:46:47 pour 8 h 50.

## I56
- Type : sans règle (aucune règle du protocole ne protège les fichiers sources)
- Cause première : étape 2
- Vue à : étape 2
- Auteur : utilisateur
- Preuve : [09:28:30] « Donc j'autorise la modif des "raw". » ; [09:28:50] IA : « 16 notes du vault renvoient à des lignes des `raw.md` » ; [09:30:03] « Bon bah on ne modifie rien alors. »

## I57
- Type : sans règle (numérotation des questions qui ne suit pas les codes du fichier)
- Cause première : étape 2
- Vue à : étape 2
- Auteur : IA
- Preuve : [09:31:32] « La numérotation était aussi devenue confuse : j'appelais « question 3 » et « question 4 » ce qui porte les codes A3 et B1 dans le fichier. »

## I58
- Type : sans règle (message de commit faux)
- Cause première : étape 0
- Vue à : étape 0
- Auteur : IA
- Preuve : [09:16:38] « Petite erreur dans le message de commit : il annonce aussi le kernel de O, alors que celui-ci était déjà commité depuis hier. »

## I59
- Type : sans règle (brief de sélection trop étroit, faux contestés)
- Cause première : étape 3
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:55:59] « L'agent les a contestés parce que ma consigne listait trop peu de façons d'écrire tes réponses. C'est un défaut de mon brief ».

## I60
- Type : sans règle (script de contrôle des citations faux)
- Cause première : étape 3
- Vue à : étape 3
- Auteur : IA
- Preuve : [09:54:39] « Mon script avait signalé 13 citations comme tirées des questions, mais c'était une erreur du script ».

## I61
- Type : sans règle (trou de la grille : aucune question sur la lisibilité des transitions)
- Cause première : étape 3
- Vue à : étape 9
- Auteur : IA
- Preuve : [15:14:15] « **la grille ne demande nulle part si une transition se lit facilement**. Ce n'est pas une fuite des juges, c'est un **trou dans la grille**. L'erreur remonte à l'étape 3 ».

## I62
- Type : sans règle (plafond de 15 cas imposé à l'agent adverse, atteint exactement)
- Cause première : étape 5
- Vue à : non vu
- Auteur : IA
- Preuve : `brief-etape5-attaque.md` : « Au plus 15 cas, les plus gênants d'abord. » ; [10:44:28] réponse de l'agent : « 15 ».

## I63
- Type : sans règle (script de contrôle de l'étape 7 faux)
- Cause première : étape 7
- Vue à : étape 7
- Auteur : IA
- Preuve : [11:13:07] « Exit code 1 » ; [11:13:11] « conv 1: 1 blocs […] G30 64 lignes non couvertes » ; [11:13:53] « il refusait à tort les plages d'une seule ligne (`L33`), et il signalait une « formule répétée » dans des notes qui n'ont qu'une ou deux transitions ».

## I64
- Type : sans règle (défaut laissé passer par les deux juges)
- Cause première : étape 8
- Vue à : étape 9
- Auteur : IA (juges)
- Preuve : [15:13:57] utilisateur : « titre : juste mais pas clair » ; [15:14:15] « **Les deux juges avaient pourtant dit oui à la clarté des titres.** C'est donc une **fuite** ».

## I65
- Type : sans règle (prédiction de l'étape 9 en pourcentages, non mesurable sur 5 blocs)
- Cause première : étape 9
- Vue à : non vu
- Auteur : utilisateur
- Preuve : [15:00:31] « je m'attends sur 5 blocs tirés au hasard à trouver 10 % de transitions floues […] 10 % d'erreur de découpage » (10 % de 5 blocs = 0,5 bloc).

## I66
- Type : sans règle (diagnostic faux dans le rapport d'étape 10)
- Cause première : étape 10
- Vue à : non vu
- Auteur : IA
- Preuve : [15:14:15] « **La grille** : il manque une question sur la lisibilité des transitions, et 4 titres dépassent 6 mots. C'est un retour à l'étape 3. » ; or les 4 titres trop longs sont un défaut de production (`contrat-O.md` : « Défauts : G5, 4 titres de plus de 6 mots (conv 1, 3, 4) »).

## I67
- Type : sans règle (status bar mal recopiée dans le contrat)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : [15:26:40] `sed -i 's/🧠 115% (224k→230k) ⚠/🧠 115% (230k) ⚠/'` ; [16:21:51] résumé : « Citation erronée de la status bar dans le contrat (« 224k→230k ») corrigée ».

## I68
- Type : sans règle (ledger porteur d'une status bar périmée)
- Cause première : clôture
- Vue à : clôture
- Auteur : IA
- Preuve : [15:22:20] « append : seance O · $15.98 » (status bar de 112 %) ; [15:26:52] « la ligne du ledger porte la status bar précédente (112 %). La tienne de clôture (115 %, 16,28 $) est notée dans le contrat. »

## I69
- Type : sans règle (relevé de coût contradictoire entre ledger et outil)
- Cause première : clôture
- Vue à : non vu
- Auteur : IA
- Preuve : [15:22:20] ledger « $15.98 » ; `cout-session.json` : `totalCostUSD` 18,14 $ ; dernière status bar [16:46:47] « 💰 $18.01 » ; la séance continue après la ligne du ledger sans correction possible (« on ne modifie pas une ligne du ledger », [15:26:52]).
