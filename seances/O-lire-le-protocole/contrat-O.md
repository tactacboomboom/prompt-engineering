# Contrat de la séance O (2026-12-02)

## Objet
Appliquer le protocole IA (étapes 0 à 10, une conversation du vault, nom en mémoire privée) au but `but-QR.md`, une étape à la fois. Demande de l'utilisateur : « on aura pas seulement conclu cette parenthèse des blocs de Q/R, mais on aura aussi fait un premier tour du protocole ia. »

## Règles
- Rien en direct : la production passe par l'étape 7, après accord sur les agents (nombre et coût).
- Arrêts de l'humain : étapes 0, 2, 6, 9, 10. Une question à la fois, réponses courtes.
- Les `raw.md` ne sont jamais modifiés (décision de l'utilisateur, étape 2).
- Aucune note du vault touchée avant l'étape 7 ; ensuite, seulement ce que la grille figée prévoit.
- Rien de privé dans `seances/`. Commit de chaque étape avec accord.
- Arrêt à 70 % de contexte : kernel, la boucle reprend à l'étape en cours.

## État
- Étape 0 : faite, `but-QR.md`.
- Étape 1 : faite. 2 agents neufs (Haiku et Opus, choix de l'utilisateur : « un avec le modèle le plus faible et l'autre le plus haut ») ; écart au protocole : aucune autre marque. Citations : 36 sur 36 présentes (script). Coût : 45 980 + 44 448 = 90 428 tokens, pour 40 000 à 70 000 annoncés (1,3 fois le haut de la fourchette).
- Étape 2 : faite, `etape2-questions.md` (30 questions fusionnées ; 16 réponses de l'utilisateur, le reste tombé ou déduit et marqué comme tel).
- Étape 3 : faite, 26 critères finaux. 2 proposeurs (Haiku 29 critères, Opus 27), 1 sélection (Sonnet) : 28 retenus, 11 contestés, 3 écartés (`etape3-criteres.md`). Citations : 28 sur 28 présentes (script). Coût : 58 326 + 46 985 + 55 113 = 160 424 tokens, pour 140 000 à 170 000 annoncés. Incident : chemin local et noms privés publiés en `513978a`, retirés en `d9a6254` ; historique non réécrit, décision de l'utilisateur : « b ».
