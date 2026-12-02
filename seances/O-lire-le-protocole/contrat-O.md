# Contrat de la séance O (2026-12-02)

## Objet
Appliquer le protocole IA (étapes 0 à 10, une conversation du vault, nom en mémoire privée) au but `but-QR.md`, une étape à la fois. Demande de l'utilisateur : « on aura pas seulement conclu cette parenthèse des blocs de Q/R, mais on aura aussi fait un premier tour du protocole ia. »

## Règles
- Rien en direct : la production passe par l'étape 7, après accord sur les agents (nombre et coût).
- Arrêts de l'humain : étapes 0, 2, 6, 9, 10. Une question à la fois, réponses courtes.
- Les `raw.md` ne sont jamais modifiés (décision de l'utilisateur, étape 2).
- Aucune note du vault touchée avant l'étape 7 ; ensuite, seulement ce que la grille figée prévoit.
- Rien de privé dans `seances/`. Commit de chaque étape avec accord.
- Clôture décidée par l'utilisateur seul ; la status bar est relevée à chaque étape pour l'analyse finale (révisé le 2026-12-02 à sa demande).

## État
- Étape 0 : faite, `but-QR.md`.
- Étape 1 : faite. 2 agents neufs (Haiku et Opus, choix de l'utilisateur : « un avec le modèle le plus faible et l'autre le plus haut ») ; écart au protocole : aucune autre marque. Citations : 36 sur 36 présentes (script). Coût : 45 980 + 44 448 = 90 428 tokens, pour 40 000 à 70 000 annoncés (1,3 fois le haut de la fourchette).
- Étape 2 : faite, `etape2-questions.md` (30 questions fusionnées ; 16 réponses de l'utilisateur, le reste tombé ou déduit et marqué comme tel).
- Étape 3 : faite, 26 critères finaux. 2 proposeurs (Haiku 29 critères, Opus 27), 1 sélection (Sonnet) : 28 retenus, 11 contestés, 3 écartés (`etape3-criteres.md`). Citations : 28 sur 28 présentes (script). Coût : 58 326 + 46 985 + 55 113 = 160 424 tokens, pour 140 000 à 170 000 annoncés. Incident : chemin local et noms privés publiés en `513978a`, retirés en `d9a6254` ; historique non réécrit, décision de l'utilisateur : « b ».
- Étape 4 : faite. Grille (Opus) : 26 questions, forme vérifiée par script (0 défaut). Vérification (Haiku) : correspondance 0 écart ; 2 écarts de sens (G10, G29), 1 contradiction avec CLAUDE.md (G10, même objet). Coût : 45 078 + 51 635 = 96 713 tokens, pour 100 000 à 130 000 annoncés.
  Décisions : G10 gardé (alerte jugée fausse par l'IA : n blocs = n-1 paires ; non contredit) ; G29 : « a) » (question transformée gardée).
  Status bar en fin d'étape 4 : « 🧠 71% (141k) … 💰 $5.32  ⏱ 3h33m · api 16m ». Étapes 0 à 3 : non relevées.
- Étape 5 : faite. 1 agent adverse (Sonnet) : 15 cas limites (`etape5-cas-limites.md`), inventés, aucune conversation lue. Coût : 49 711 tokens, pour 55 000 à 75 000 annoncés.
- Étape 6 : faite, `etape6-decisions.md` (7 thèmes tranchés) ; grille figée `grille-figee.md` (27 questions, révisée par l'IA de séance, correspondance non revérifiée par un agent).
  Status bar en fin d'étape 6 : « 🧠 84% (168k) ⚠ … 💰 $7.34  ⏱ 3h11m · api 21m » (durée inférieure au relevé précédent, 3h48m : à expliquer).
- Étape 7 : lancée. 6 agents Sonnet, un par conversation. Empreintes des `raw.md` et liste des fichiers relevées avant (hors repo).
  Status bar en fin d'étape 5 : « 🧠 77% (154k) ⚠ … 💰 $6.15  ⏱ 3h48m · api 18m ».
- Étape 7 : faite. 6 notes écrites (3, 14, 17, 15, 2, 10 blocs). Coût : 57 176 + 84 036 + 63 833 + 74 976 + 70 155 + 65 516 = 415 692 tokens, pour 400 000 à 550 000 annoncés. Durées des agents : 21 à 60 s.
  Contrôle par script (partie mécanique de la grille) : G17 `raw.md` intacts ; 6 fichiers ajoutés, 0 retiré, aucun autre fichier. Défauts : G5, 4 titres de plus de 6 mots (conv 1, 3, 4) ; G30, 1 ligne non couverte (conv 2, 3, 6). Fausses alertes du script corrigées : plages d'une seule ligne (`L33`) refusées à tort ; G11 inapplicable sous 3 transitions.
  Recoupement : conv 4 et 6 donnent 15 et 10 blocs, comme les N1 de l'ancienne méthode.
  Status bar en fin d'étape 7 : « 🧠 97% (193k) ⚠ … 💰 $10.16  ⏱ 4h21m · api 27m ».
- Étape 8 : option b) choisie par l'utilisateur (« ok pour b) ») : 2 juges (Haiku, Opus) sur 3 conversations tirées au sort par script (random.sample) : conv 2 3 6 (ordre alphabétique des dossiers). Écart au protocole : 3 conversations sur 6 jugées.
  Résultat étape 8 : accord 23/30 (77 %). Désaccords Haiku/Opus : conv 2 G8, G9, G16 ; conv 3 G11 ; conv 6 G9, G11, G16. « Non » communs : conv 2 G18 ; conv 3 G4, G6, G8, G9, G18 ; conv 6 G8, G18. Citations : 96, dont 2 introuvables (script). Verdicts hors repo (citent les conversations). Coût : 76 292 + 90 098 + 72 960 + 93 098 + 106 148 + 99 425 = 538 021 tokens, pour 380 000 à 430 000 annoncés (1,25 fois le haut).
  Désaccords tranchés par l'utilisateur : « Je suis d'accord à 100% avec Opus et à 0 % avec Haiku. » Verdicts retenus = ceux d'Opus ( conv 2 : 4 non, conv 3 : 6 non, conv 6 : 3 non). Non précisé : s'il a relu les blocs ou tranché sur le tableau seul.
  Méthode de l'utilisateur : « J'ai tranché à l'aide de ton tableau avec les noms et les questions en clair, sans codes et en étant parti regarder dans les raw des conversations sur Obsidian. Par contre pour les transitions j'ai pris 2 ou 3 blocs au hasard pas tous les blocs. Et ça passait le test. »
  Précision de l'utilisateur : « J'ai pas relu les raw, j'ai pris chaque ligne du tableau et j'ai lu quelques titres et transitions de chacunes des conversations choisies. Et pour la ligne du découpage j'ai été fouiller dans leur raw à quelques blocs pas toute la conv. » Sens de « ça passait le test » : non tranché (déduit par l'IA : verdict d'Opus confirmé, puisqu'il donne raison à Opus).
- Étape 9 : prédiction de l'utilisateur, écrite avant le tirage : « je m'attends sur 5 blocs tirés au hasard à trouver 10 % de transitions floues, 10% de transitions pas complètes, 0 titres faux, 10 % de titres floues, 10 % d'erreur de découpage. »
  Tirage (random.sample sur 41 blocs, après un premier tirage perdu sur erreur d'affichage, jamais vu) : conv 2 bloc 7 ; conv 3 blocs 6, 8, 14, 16.
  Vérification de l'utilisateur, conv 2 bloc 7 : « 1 découpage : vrai. 2 titre : juste mais pas clair (synthèse de la conversation je trouve ça trop juste). 3 transition : "Tu en tires une déduction : la vérité viendrait de plusieurs classements aux biais explicites." phrase trop complexe à comprendre. » Blocs 6, 8, 14, 16 de conv 3 : « Je n'ai pas fait le travail pour les autres. Trop la flemme. »
  Lecture de l'IA : 1 bloc vérifié sur 5 (P22 observé : la part humaine sautée). Sur ce bloc : titre jugé « pas clair » alors que les deux juges ont dit oui à la clarté des titres (fuite : 1) ; transition « trop complexe » : la grille n'a aucune question sur la lisibilité des transitions (trou de la grille, pas fuite des juges).
- Étape 10 : non faite, décision de l'utilisateur : « inutile de procéder à l'étape 10 qui permet de démarrer un nouveau cycle. Il s'agissait surtout d'une parenthèse. On a pas besoin que les sommaires ainsi créé soient parfait. D'autant que c'est l'IA qui va les lire pas moi. » Revue de la séance : ailleurs (séance P).
  Status bar de clôture : « 🧠 112% (224k) ⚠ … 💰 $15.98  ⏱ 7h18m · api 41m ». Coût des agents (étapes 1 à 8) : 1 356 359 tokens.
  Phrase de l'utilisateur à la clôture (appui du kernel D2) : « Mais j'ai capté la méta genre sur un autre projet quand on arrive à l'étape 10 on fait un genre de refinement et on relance le protocole. »
- Clôture (prompt de l'utilisateur), status bar : « 🧠 115% (230k) ⚠ … 💰 $16.28  ⏱ 7h26m · api 42m ». Vérification à l'aveugle : PASSE AVEC RÉSERVES, 6 écarts (`verif-cloture-2026-12-02.md`) ; corrigés : 1, 2, 4, 6. Non corrigés : 3 (historique git, décision de l'utilisateur), 5 (ligne du ledger sans heures : le ledger ne se modifie pas).
- Après la clôture (ajout d'un sujet à analyser dans le kernel de P), status bar : « 🧠 119% (238k) ⚠ … 💰 $17.54  ⏱ 8h25m · api 45m ».
  Correction de l'incident : un nom de conversation était déjà publié en `647a501` (étape 0), pas seulement en `513978a`.
