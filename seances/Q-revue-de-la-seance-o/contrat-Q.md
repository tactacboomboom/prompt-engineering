# Contrat de la séance Q (2026-12-03)

## Objet
Appliquer le protocole IA (`protocole/protocole-ia.md`, v0, étapes 0 à 10) au but `but.md` : la revue de la séance O. Demande de l'utilisateur : « on va appliquer le protocole. […] c'est le réel qui va nous faire progresser. Faire le travail in-line c'est devenu hasbeen. »

## Règles
- Rien en direct : la production passe par l'étape 7, après accord sur les agents (nombre et coût).
- Agents isolés : chaîne de dossiers vierges de P (`claude -p --disable-slash-commands`, lancé hors de `00_MES-PROJETS`) ; seul l'orchestrateur touche au projet. Pas d'outil Agent.
- Arrêts de l'humain : étapes 0, 2, 6, 9, 10, et désaccords des juges à l'étape 8. Une question à la fois, en clair.
- Commit de chaque étape avec accord. Logs publiés (décision de l'utilisateur sur Q2, 2026-12-03).
- Clôture décidée par l'utilisateur ; status bar relevée à chaque étape.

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
  Mesure du juge : 3 erreurs semées (`cle-erreurs-semees-etape1.md`), 3 trouvées, 0 fausse alerte. Limite : les erreurs semées étaient grossières ; le juge n'est pas mesuré sur des fautes subtiles.
  Status bar en fin d'étape 1 : « 🧠 48% (96k) … 💰 $1.61  ⏱ 48m · api 4m ».
