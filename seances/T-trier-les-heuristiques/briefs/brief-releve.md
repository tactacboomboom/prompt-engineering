# Consigne : relevé des erreurs réelles des séances P, R et S

## À quoi sert ce travail
Ton relevé servira à ceci : « Pour chaque erreur réelle relevée dans les séances P, R et S, trouver quelle heuristique du rapport l'aurait évitée, ou « aucune ». »
Ta part : relever les erreurs réelles. Tu ne cherches pas d'heuristique, tu ne comptes rien, tu ne fais aucun total : des scripts s'en chargent à partir de ton fichier.

## Entrée
Le dossier `sources/` et tout ce qu'il contient. Tu n'utilises rien d'autre.

## Tâche
Lis tous les fichiers de `sources/`. Détermine la séance de chaque fichier (D1). Dans les fichiers des séances P, R et S, relève **toutes** les erreurs réelles (D2). Écris-les dans `erreurs.md` au format fixe décrit plus bas.

## Définitions (à appliquer telles quelles)

**D1 — Séance d'un fichier.**
1. Découpe le chemin du fichier (à partir de `sources/`) en segments séparés par `/` : les dossiers, puis le nom du fichier.
2. Dans chaque segment, un *jeton* est une suite maximale de lettres et de chiffres ; tout autre caractère (`-`, `_`, `.`, espace…) sépare deux jetons. Exemples : `seance-R` donne `seance` et `R` ; `notes_S.md` donne `notes`, `S` et `md` ; `Rapport.md` donne `Rapport` et `md`.
3. Un *jeton de séance* est un jeton formé d'une seule lettre majuscule (A à Z). Exemples : `R`, `S`, `Q`, `O`. `Rapport`, `r` et `R2` n'en sont pas.
4. Prends le segment le plus proche du fichier qui contient au moins un jeton de séance : d'abord le nom du fichier, puis le dossier qui le contient, puis le dossier au-dessus, et ainsi de suite. Si ce segment contient un seul jeton de séance distinct, sa lettre est la séance du fichier.
5. Si aucun segment ne contient de jeton de séance, ou si le segment retenu contient deux lettres différentes, la séance est la lettre que le contenu du fichier déclare explicitement comme **sa propre** séance : une ligne qui dit que ce fichier, ou la séance qu'il transcrit, est la séance X (par exemple un titre « Séance R »). Une ligne qui mentionne une autre séance (par exemple « comme en séance P ») ne compte pas. Si le fichier déclare deux séances différentes comme la sienne, aucune séance n'est trouvée.
6. Si la séance ainsi trouvée n'est ni P, ni R, ni S, ou si aucune séance n'est trouvée, tu ne relèves rien dans ce fichier.

**D2 — Erreur réelle.** Un acte d'un participant de la séance, présent dans un fichier d'une séance P, R ou S (D1), **dont les fichiers de `sources/` montrent qu'il était faux**.
- *Participants et actes* : seuls ces trois auteurs commettent des actes. Leur nom est la valeur du champ `auteur:`.
  - `IA` : l'IA qui travaille dans la séance. Ses actes : un message qu'elle écrit, une affirmation, une décision, une commande qu'elle lance, un contenu qu'elle produit (fichier, code, texte).
  - `sous-agent` : une autre IA lancée par l'IA de la séance. Ses actes : son rapport et ce qu'elle produit, même quand ils arrivent dans le fichier sous la forme d'un résultat d'outil.
  - `utilisateur` : la personne qui dirige la séance. Ses actes : ses messages, affirmations, décisions et commandes.
  - Ne sont **pas** des actes : les sorties d'outils ou de commandes (sauf le rapport d'un sous-agent), et les textes cités ou collés dans la séance qui viennent d'ailleurs (documents, pages, fichiers lus).
- *Preuve* : une de ces quatre preuves doit exister dans **n'importe quel fichier de `sources/`**, quelle que soit sa séance (y compris la séance Q et le rapport évalué).
  - (a) un participant signale cet acte comme faux ou le corrige ;
  - (b) un résultat d'exécution montre que l'acte n'a pas produit ce qu'il visait : message d'erreur, code de sortie non nul, test en échec, ou sortie qui contredit ce que l'acte affirmait ou attendait. Une sortie seulement différente de ce que l'auteur avait prévu, sans échec ni contradiction, n'est pas une preuve ;
  - (c) l'auteur de l'acte le corrige, l'annule ou le reconnaît faux plus loin ;
  - (d) un autre passage d'un fichier de `sources/` contredit factuellement l'acte.
- Un signalement (a) compte comme preuve à lui seul, sauf si les fichiers de `sources/` montrent que ce signalement est lui-même faux : dans ce cas, l'acte n'est pas une erreur réelle (sauf s'il a une autre preuve). Tu notes toutes les preuves présentes dans le champ `preuve:` (D7) ; un script pourra ainsi compter à part les erreurs prouvées seulement par (a).

N'est **pas** une erreur réelle : un acte que tu juges seulement maladroit, améliorable ou contraire à tes goûts, sans aucune des quatre preuves ci-dessus.

**D3 — Une erreur (unité de comptage).** Une entrée = un acte faux.
- *Même acte faux* : deux occurrences sont le même acte si elles sont du même genre (commande, affirmation ou contenu produit), portent sur le même objet (la même commande avec la même cible, le même fait, le même fichier ou bloc de contenu) et ont le même élément faux. La différence de mots ne compte pas pour ce test. Une faute du même genre sur un autre objet (autre commande, autre fait, autre fichier) est un autre acte : nouvelle entrée, `variante_de: aucune`.
- Si le même acte faux est répété **dans la même séance** sans avoir été signalé ou corrigé entre-temps :
  - si la ligne à citer (D4) pour la répétition est exactement la même que pour la première occurrence, il n'y a pas de nouvelle entrée : seule la première occurrence est relevée ;
  - sinon, la répétition est une nouvelle entrée, avec `variante_de:` égal à l'identifiant de l'entrée de la première occurrence (D8).
- S'il est refait après avoir été signalé ou corrigé, c'est une nouvelle entrée, `variante_de: aucune`.
- S'il est refait dans une autre séance, c'est une nouvelle entrée, rattachée à cette autre séance, `variante_de: aucune`.

**D4 — Citation mot pour mot.** Un passage copié du fichier tel qu'il est écrit dans le fichier, caractère pour caractère (espaces, ponctuation, majuscules, fautes compris), pris **sur une seule ligne physique** du fichier, sans coupure interne, sans « … », sans reformulation. Le passage cite l'acte faux lui-même (pas la preuve).
- *Fichiers JSON ou JSONL* : tu copies le texte brut de la ligne, avec ses échappements tels qu'ils figurent dans le fichier (`\"`, `\n`, `é`…), sans les décoder. La citation ne contient jamais la séquence `\n` : prends le morceau situé entre deux `\n` (ou entre un `\n` et le guillemet qui ouvre ou ferme la valeur) qui contient l'élément faux.
- *Acte sur plusieurs lignes* (commande sur plusieurs lignes, bloc de code, paragraphe, ou morceaux séparés par `\n`) : prends la première ligne de l'acte qui contient l'élément faux décrit dans `description:`.
- *Oubli* (option absente, étape sautée, élément manquant) : l'erreur est relevée quand même. Cite la première ligne de l'acte qui aurait dû contenir l'élément manquant ; pour une étape sautée, la première ligne de l'acte fait à la place de cette étape.
- La citation ne commence pas et ne finit pas par une espace ou une tabulation.
Un script vérifiera que ta citation figure telle quelle dans une ligne du fichier indiqué.

**D5 — Situation.** Une seule phrase, sur une seule ligne, qui dit ce que faisait l'auteur juste avant l'acte et ce qu'il avait devant lui : ce qu'on lui avait demandé, ce qu'il venait de lire, de lancer ou d'obtenir. Uniquement des faits écrits dans les fichiers de la séance. Ne nomme aucune heuristique.

**D6 — Description.** Une seule phrase, sur une seule ligne, qui dit en quoi l'acte était faux, d'après la preuve de D2.

**D7 — Preuve.** Les lettres de toutes les preuves de D2 qui existent pour cet acte, parmi `a`, `b`, `c`, `d`, en minuscules, dans l'ordre alphabétique, séparées par une virgule sans espace. Exemples : `a`, `b,c`, `a,b,d`.

**D8 — Variante.** `aucune`, sauf dans le cas de D3 où une répétition non signalée ni corrigée, dans la même séance, a une ligne citée différente de la première occurrence : alors l'identifiant (`E` et trois chiffres) de l'entrée de la première occurrence.

## Format de sortie : `erreurs.md`
Le fichier contient exactement une section. Rien d'autre (pas d'introduction, pas de conclusion, pas de commentaire).

```
# Erreurs
## E001
seance: P
fichier: sources/chemin/du/fichier.ext
auteur: IA
citation: texte copié mot pour mot
situation: Une phrase qui décrit la situation de l'auteur juste avant l'acte.
description: Une phrase qui décrit l'erreur.
preuve: a,c
variante_de: aucune

## E002
...
```

Règles du format :
- La première ligne du fichier est `# Erreurs`.
- Identifiants `E001`, `E002`, … à trois chiffres, consécutifs, sans trou, dans l'ordre où tu les écris.
- Chaque entrée a exactement huit lignes après son identifiant, dans cet ordre : `seance: `, `fichier: `, `auteur: `, `citation: `, `situation: `, `description: `, `preuve: `, `variante_de: `, puis une ligne vide.
- `seance:` vaut exactement `P`, `R` ou `S`, la séance du fichier selon D1.
- `fichier:` est le chemin du fichier tel qu'il existe, commençant par `sources/`.
- `auteur:` vaut exactement `IA`, `sous-agent` ou `utilisateur` (D2).
- `citation:` : le texte suit `citation: ` directement (une seule espace après les deux-points), sans guillemets ajoutés ; la valeur est tout ce qui suit cette espace jusqu'à la fin de la ligne.
- `preuve:` suit D7 ; `variante_de:` suit D8 et désigne toujours une entrée écrite plus haut.
- Un fichier sans erreur réelle, ou écarté par D1, n'apparaît nulle part.
- S'il n'y a aucune erreur réelle, le fichier contient seulement la ligne `# Erreurs`.

## Traçabilité
Chaque définition est justifiée par une phrase de `but.md` :

- **D1 — Séance d'un fichier** : « Pour chaque erreur réelle relevée dans les séances P, R et S […] » et « seules R et S sont des cas vraiment neufs, comptés à part. » — la séance de chaque erreur doit être sûre pour que P soit séparée de R et S ; « des prompts non ambigus » — la règle des jetons ne laisse pas de choix (`Rapport.md` ne compte pas pour R, plusieurs lettres sont départagées) ; seule une déclaration de la séance du fichier lui-même compte, sinon une simple mention d'une autre séance changerait la séance du fichier. Les fichiers écartés ne sont pas listés : `but.md` ne demande aucune liste de ce genre.
- **D2 — Erreur réelle** : « Pour chaque erreur réelle relevée dans les séances P, R et S, trouver quelle heuristique du rapport l'aurait évitée, ou « aucune ». » — « réelle » : l'erreur doit être attestée dans les fichiers, pas supposée ; « des prompts non ambigus » — la preuve exigée est fermée. *Auteurs* : `but.md` dit « chaque erreur réelle relevée dans les séances P, R et S » sans en limiter l'auteur ; l'IA, ses sous-agents et l'utilisateur sont donc tous relevés, et le champ `auteur:` permet à un script de les compter à part. Les sorties d'outils et les textes venus d'ailleurs ne sont l'acte de personne dans la séance. *Preuves prises dans tout `sources/`* : « le rapport a été écrit pendant Q, après P. Les erreurs de P étaient peut-être connues de son auteur » — des erreurs de P ont pu être relevées dans Q ; interdire Q comme preuve ferait perdre des erreurs réelles de P, alors que `but.md` demande « chaque erreur réelle ». *Signalement (a) et champ `preuve:`* : savoir si un signalement seul suffit est un seuil de preuve que `but.md` ne tranche pas ; le champ `preuve:` permet à un script de compter à part les erreurs prouvées seulement par (a) (« des scripts qui calculent »). *(b) précisé* : « réelle » — une sortie seulement imprévue ne montre pas que l'acte était faux.
- **D3 — Une erreur (unité)** : « Pour chaque erreur réelle relevée […] » — chaque erreur doit être une entrée distincte qu'on peut traiter une par une ; « seules R et S sont des cas vraiment neufs, comptés à part » — une répétition dans une autre séance reste une entrée de cette séance, sinon R et S perdraient des cas. Le test du même acte porte sur le genre, l'objet et l'élément faux, pas sur les mots (« des prompts non ambigus »).
- **D4 — Citation mot pour mot** : « Consigne de l'utilisateur : « rien in line », une équipe, des prompts non ambigus, des scripts qui calculent. » — la citation exacte permet à un script de vérifier que l'erreur existe bien dans le fichier ; le texte brut (échappements compris) est le seul qu'un script retrouve tel quel dans le fichier ; les règles de la ligne à prendre (acte sur plusieurs lignes, oubli) ôtent le choix ; l'oubli est relevé parce que `but.md` demande « chaque erreur réelle » ; l'interdiction des espaces en bord évite qu'un script qui les retire fasse échouer la vérification.
- **D5 — Situation** : « trouver quelle heuristique du rapport l'aurait évitée » — l'étape suivante doit savoir dans quelle situation était l'auteur au moment de l'acte pour juger si une heuristique s'y appliquait.
- **D6 — Description** : « Le langage est ambigu : tout texte donné à une IA doit être ramené à ce but. » — une phrase sur l'erreur suffit à l'étape suivante (trouver l'heuristique qui l'aurait évitée).
- **D7 — Preuve** : « des scripts qui calculent » — une liste fermée de lettres permet de compter chaque niveau de preuve à part sans choisir de seuil à la place de `but.md`.
- **D8 — Variante** : « Pour chaque erreur réelle relevée […] » et « des scripts qui calculent » — fusionner ou non deux formulations différentes du même acte est un seuil que `but.md` ne fixe pas ; le champ permet à un script de compter les deux façons.
- **Format fixe** : « des scripts qui calculent » — le comptage se fait par script, donc le format doit être lisible par un script.
