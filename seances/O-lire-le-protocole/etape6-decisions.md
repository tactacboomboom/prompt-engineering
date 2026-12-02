# Étape 6 : trancher les cas limites (2026-12-02)

Cas de `etape5-cas-limites.md`, regroupés par l'IA de séance en 7 thèmes, du plus lourd pour la production au plus léger. Options proposées par l'IA ; décision de l'utilisateur mot pour mot. Ces décisions s'ajoutent au but comme jurisprudence ; ensuite la grille est figée.

1. Découpage des blocs : C2, C3, C4, C12
2. Place des transitions : C1
3. Renvois : C9, C10
4. Contenu de la note : C13, C14
5. Titres : C5, C11
6. Transitions, jugement : C6, C7, C8
7. Dossiers : C15

## Décisions
### Thème 1, découpage (C2, C3, C4, C12)
Proposé par l'IA : (1) messages de l'utilisateur consécutifs = un seul bloc, une plage utilisateur qui les couvre ; (2) message d'ouverture de l'IA = bloc 0 avec plage IA seule ; question finale sans réponse = dernier bloc avec plage utilisateur seule ; aucune ligne perdue ; (3) un message court (« oui ») forme un bloc comme les autres ; (4) les deux plages peuvent partager une ligne.
Décision : « oui ».

### Thème 2, place des transitions (C1)
Options a) sous le bloc quitté, b) au-dessus du bloc ouvert. Décision : « ni l'un ni l'autre. Je veux une belle mise en forme avec saut de ligne. Il faut de l'espace sans faire de la rallonge. je veux pouvoir lire facilement sans scroller l'écran. »
Format montré par l'IA, accepté (« a) ») : une ligne par bloc `**k. Titre** (↩ j) · toi La-b · IA Lc-d`, ligne vide, transition en retrait sur sa propre ligne entre les deux blocs, introduite par `↓`, ligne vide. Pas de transition après le dernier bloc. Limite dite par l'IA : environ 4 lignes par bloc, une conversation de 15 blocs dépasse un écran.
Effet sur la grille : G19 (« transition écrite sous le titre ») est remplacé par ce format.

### Thème 3, renvois (C9, C10)
Proposé par l'IA : renvoi ↩ seulement quand un bloc rouvre la question d'un bloc antérieur (reprise ou contradiction) ; une simple mention ne compte pas ; le renvoi pointe le bloc dont la question est rouverte, pas le bloc d'avant. Décision : « oui ».

### Thème 4, contenu de la note (C13, C14)
Proposé par l'IA : en tête `# Sommaire` puis une ligne `<n> blocs` ; ensuite la liste au format du thème 2 ; rien d'autre (ni introduction, ni ligne de flèches, ni métadonnées). Décision : « oui ».

### Thème 5, titres (C5, C11)
Proposé par l'IA : au plus 6 mots, sans verbe conjugué ; « clair » = clair pour l'utilisateur (lecteur actuel, `but.md` du projet). Décision : « oui ».

### Thème 6, jugement des transitions (C6, C7, C8)
Proposé par l'IA : chaque transition nomme explicitement le déclencheur (ce qui, dans le bloc n, amène le bloc n+1) et le lien (suite, objection, retour…), l'implicite ne compte pas ; le script signale les transitions de plus de deux phrases, la lecture tranche, une abréviation ne coupe pas une phrase ; plus d'un tiers des transitions d'une note qui commencent ou finissent par la même formule = gabarit, refusé. Décision : « oui ».

### Thème 7, dossiers (C15)
Fait vérifié par l'IA : chaque dossier de conversation a un seul `raw.md`, aucun sous-dossier, notes nommées `<préfixe>-N1.md` à `<préfixe>-N4.md`.
Proposé par l'IA : note `<préfixe>-sommaire.md` ; aucun autre fichier laissé ; aucun lien vers les notes des autres conversations. Décision : « Ok, mais je veux un caractère au début du titre de la note qui le place de facto en haut du dossier visuellement. Un 0 ou autre qui permet de faire monter la note tout en haut. Je ne la veux pas au milieu ni à la fin à cause d'un problème d'ordre alphabétique et de priorités. »
Retenu : `0-<préfixe>-sommaire.md` (le chiffre se range avant les lettres dans le tri par nom).

## État
Étape 6 finie le 2026-12-02. Grille figée : `grille-figee.md`.
