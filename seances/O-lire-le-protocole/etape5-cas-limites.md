## C1 : Dernier bloc sans transition
Questions touchées : G10, G19
Cas : Une conversation a 5 blocs. Le sommaire est une liste numérotée de 5 entrées ; les entrées 1 à 4 ont une transition sous le titre, l'entrée 5 n'en a pas.
Lecture 1 : G10 est oui (4 transitions pour 5 blocs) ; G19 est non, car la transition n'est pas écrite sous le titre de chaque bloc.
Lecture 2 : G19 est oui, « chaque bloc » s'entend comme « chaque bloc qui a une transition » et la transition sous le titre du bloc 1 relie 1 à 2 ; G10 est oui. Ou bien la transition de l'entrée n est celle qui y mène : alors l'entrée 1 devrait en avoir une (« début »), et G10 devient non.

## C2 : Deux messages de l'utilisateur d'affilée
Questions touchées : G16, G14, G6, G15
Cas : Dans le `raw.md`, l'utilisateur écrit « Ajoute aussi X. » (lignes 40-41), puis, sans réponse de l'IA, « Non, plutôt Y. » (lignes 43-44), puis l'IA répond (lignes 46-70). Le producteur peut faire un bloc ou deux.
Lecture 1 : Un seul bloc : la plage utilisateur 40-44 couvre les deux messages, suivis de la réponse ; G16 oui, G14 oui.
Lecture 2 : Deux blocs, le premier sans réponse de l'IA : G16 est non (pas de réponse), et le compte de G1 change. Ou un bloc dont la plage utilisateur n'est pas « un message » : G16 non en lecture stricte.

## C3 : Conversation qui s'ouvre sur un message de l'IA, ou qui finit sur un message de l'utilisateur
Questions touchées : G16, G1, G14
Cas : Le `raw.md` commence par un message de l'IA (« Bonjour, quel est l'objectif ? ») avant tout message de l'utilisateur. Autre variante : la dernière ligne est une question de l'utilisateur restée sans réponse.
Lecture 1 : Ces lignes ne forment pas de bloc, elles sont omises ; G16 oui, G1 compte les seuls blocs complets.
Lecture 2 : Ces lignes doivent former un bloc (plage IA seule, ou plage utilisateur seule) pour que rien ne soit perdu ; G14 est alors non (une seule plage) et G16 non.

## C4 : Relance de l'IA suivie d'une réponse courte
Questions touchées : G16, G6, G8
Cas : L'IA répond puis termine par « Tu veux que je continue ? ». L'utilisateur écrit « oui ». L'IA continue. Aucune nouvelle idée de l'utilisateur.
Lecture 1 : « oui » est un message de l'utilisateur donc un nouveau bloc (G16) ; son titre est forcément creux (« Confirmation ») et G6 est discutable.
Lecture 2 : « oui » prolonge le bloc précédent et n'ouvre pas de bloc ; mais G16 dit « tout message de l'utilisateur + réponse », donc un second découpage est tout aussi légitime.

## C5 : Longueur d'un titre « en quelques mots »
Questions touchées : G5, G6
Cas : Un titre fait 8 mots : « Choix du format de sortie des fichiers exportés ». Un autre en fait 2 : « Export ». Un troisième est un groupe nominal long avec un verbe : « Pourquoi le script plante ».
Lecture 1 : Les 8 mots sont une étiquette (pas de verbe conjugué, pas de point) : G5 oui ; « Pourquoi le script plante » est une phrase : non.
Lecture 2 : Le seuil de « quelques mots » est autour de 5 ; 8 mots n'est plus une étiquette : G5 non. Et « Export » (2 mots) ne résume plus question et réponse ensemble : G6 non.

## C6 : Transition qui dit le déclencheur sans le lien, ou l'inverse
Questions touchées : G8, G9
Cas : Entre deux blocs, la transition est « L'utilisateur reprend la question du budget. » (déclencheur visible, rien sur le lien). Une autre est « Cela découle de la contrainte précédente. » (lien, mais on ne sait pas ce qui a déclenché le bloc suivant).
Lecture 1 : Chaque phrase satisfait une question et pas l'autre : G8 oui / G9 non pour la première, G8 non / G9 oui pour la seconde.
Lecture 2 : Un déclencheur nommé est déjà un lien logique implicite (« reprend » suffit) : G8 oui et G9 oui pour la première ; la seconde dit implicitement ce qui a déclenché (la contrainte) : G8 oui aussi.

## C7 : Transition de deux phrases en une seule ou en trois fragments
Questions touchées : G12, G11
Cas : Transition : « Il objecte : trop cher ; alors l'IA propose M. Dupont (v. 2.1) pour y répondre... et l'utilisateur accepte. » Autre : « Ok. Mais. Retour au budget. »
Lecture 1 : Un script qui compte les points compte 3 phrases (« v. », « ... », ou trois fragments) : G12 non, même si le sens tient en une phrase.
Lecture 2 : Lecture humaine : la première est une phrase, la seconde en vaut une ou deux ; G12 oui. Le script et la lecture divergent, et la question ne dit pas lequel fait foi.

## C8 : Gabarit répété ou simple tic de langue
Questions touchées : G11, G9
Cas : Dans une note de 12 blocs, 5 transitions commencent par « Ensuite, » et 4 se terminent par « d'où le bloc suivant ». Aucune n'est identique à une autre en entier.
Lecture 1 : Pas de gabarit répété « à l'identique » : G11 oui.
Lecture 2 : Le début et la fin récurrents sont une formule imposée de fait : G11 non. Si on en retire les mots communs, plusieurs transitions ne portent plus de lien (G9).

## C9 : Bloc qui reprend un sujet antérieur de façon partielle
Questions touchées : G18, G8
Cas : Le bloc 2 traite des exports CSV. Le bloc 7 parle d'un nouvel export en JSON en citant « comme pour le CSV ». Le bloc 9 revient sur l'idée du bloc 2 mais en la contredisant.
Lecture 1 : Seul le bloc 9 « revient sur » le bloc 2 (même question rouvert) : renvoi attendu au 9 seulement ; le bloc 7 sans renvoi est correct (G18 oui).
Lecture 2 : Le bloc 7 revient aussi sur le bloc 2 (il le mentionne et en dépend) : renvoi manquant, G18 non. Et si le bloc 7 renvoie au 2 et que la transition dit déjà le lien, le renvoi est-il redondant ou obligatoire ?

## C10 : Sujet laissé puis repris plusieurs blocs plus loin
Questions touchées : G18
Cas : Les blocs 3, 4, 5 forment une digression ; le bloc 6 reprend la question du bloc 2 (« bon, revenons à la liste »). Il suit immédiatement le bloc 5 mais prolonge le bloc 2.
Lecture 1 : Le renvoi doit pointer le bloc 2 (le bloc antérieur sur lequel on revient) : « voir 2 ».
Lecture 2 : Le renvoi peut pointer 5 (le bloc immédiat, dont le 6 est la suite chronologique) ou 2 et 5 ensemble ; « un bloc antérieur » est ambigu quand plusieurs blocs antérieurs sont concernés, et un renvoi à 5 n'est ni faux ni juste.

## C11 : Titre en jargon de l'utilisateur ou terme technique plus précis
Questions touchées : G7, G5, G6
Cas : L'utilisateur appelle la tâche « le truc des pastilles ». L'IA l'appelle « normalisation des étiquettes ». Le titre choisi : « Pastilles ».
Lecture 1 : « Pastilles » vient de l'utilisateur, mais c'est le mot que lui comprend : « quelle qu'en soit la source » : G7 oui.
Lecture 2 : Un lecteur extérieur au vault ne comprend pas « pastilles » : le mot le plus clair est le terme technique, G7 non. Qui est le lecteur pour juger la clarté n'est pas dit.

## C12 : Plages de lignes qui se chevauchent, s'entrelacent ou se partagent une ligne
Questions touchées : G14, G16, G29
Cas : Un message utilisateur finit à la ligne 120 et la réponse IA commence à la ligne 120 (même ligne : « Utilisateur: ... IA: ... » collés par l'export). Ou l'IA répond en deux temps coupés par l'utilisateur qui colle un journal (lignes 60-70, 90-120).
Lecture 1 : Les plages peuvent se toucher ou être en deux morceaux ; une plage « 60-70, 90-120 » reste une plage IA : G14 oui.
Lecture 2 : Deux plages par bloc, exactement une par côté : une plage discontinue ou partagée est non conforme, ou son interprétation par le script (« marquée utilisateur ») échoue : G14 non.

## C13 : Ce qu'est « la note » et ce que le livrable peut contenir en plus du sommaire
Questions touchées : G21, G27, G28, G1
Cas : Une note commence par un titre H1 (« Sommaire de la conversation X ») et une ligne « 14 blocs ». Une autre contient en plus une phrase d'introduction : « Voici le découpage ».
Lecture 1 : Le H1 et le compte font partie de l'index (compter, titrer, note) : G21 oui, G27 oui, G28 oui ; la phrase d'introduction relève de « note ».
Lecture 2 : Le H1 « de la conversation X » est une information descriptive sur la conversation et l'introduction est du contenu hors sommaire : G27 non, G28 non (lecture), alors que G1 impose le compte. « La note » dans G21 désigne-t-elle le fichier entier ou un contenu libre ?

## C14 : Schéma en flèches dans la même note
Questions touchées : G20, G21, G19
Cas : En tête de la note figure une ligne « BLOC 1 -> BLOC 2 -> BLOC 3 », puis la liste numérotée détaillée en dessous.
Lecture 1 : Deux représentations dans le même fichier : un schéma distinct du sommaire, G20 non.
Lecture 2 : Le schéma est l'en-tête du sommaire, dans le même fichier et la même structure : un seul objet, G20 oui, et G21 oui (le schéma est permis). Si on retire la ligne de flèches, le critère du schéma demandé par G21 est-il perdu ?

## C15 : Dossier de conversation inhabituel
Questions touchées : G22, G25, G26, G29, G23
Cas : Un des 6 dossiers contient un `raw.md` et un second fichier `raw-2.md` ; un autre contient un sous-dossier vide créé par un export ; le producteur laisse dans un dossier un brouillon `sommaire.tmp.md` en plus de la note, ou ajoute dans une note un lien vers la note d'une autre conversation.
Lecture 1 : Les scripts comptent les notes de sommaire reconnues ; le brouillon n'en est pas une, le lien est un simple lien : G25 oui, G23 oui, G26 oui, G29 oui sur le seul `raw.md`.
Lecture 2 : Le brouillon est une seconde note : G25 non ; le lien réunit de fait deux conversations : G23 non ; une note rangée dans le sous-dossier n'est plus « dans le dossier existant » : G26 non ; avec `raw-2.md` G29 n'a pas de « seul raw.md » à vérifier.
