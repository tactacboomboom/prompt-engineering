## brief-releve.md
- Exigences sans appui dans but.md :
  - « Si ni le chemin ni le contenu n'indiquent la séance, ou si elle n'est ni P, ni R, ni S, tu ne relèves rien dans ce fichier et tu l'inscris dans la section `# Fichiers ignorés`. » — but.md ne demande aucune liste des fichiers ignorés ; écarter le fichier suffit au but, l'inscrire est une sortie en plus.
  - « Une de ces quatre preuves doit exister dans `sources/` : » — but.md dit « erreur réelle », pas « erreur reconnue dans les fichiers » ; la liste fermée de quatre preuves écarte une erreur réelle que personne n'a relevée dans `sources/`. C'est un critère plus étroit que « réelle ».
- Ambiguïtés restantes :
  - « la lettre (P, R ou S) qu'indique son chemin (nom du fichier ou d'un dossier qui le contient) » — lecture 1 : la lettre doit apparaître comme désignation de séance (`seance-R`, `R/`) ; lecture 2 : toute lettre P, R ou S présente dans le chemin (`Rapport.md`, `notes-S.md`, `sources/P/revue-R.md`). Rien ne dit quoi faire si le chemin contient plusieurs de ces lettres.
  - « Un acte présent dans un fichier d'une séance P, R ou S » — lecture 1 : seulement les actes de l'IA qui travaillait pendant la séance (ceux qu'une heuristique aurait pu éviter) ; lecture 2 : tout acte, y compris ceux de l'utilisateur, d'un outil ou d'un texte cité.
  - « (d) un autre passage de `sources/` contredit factuellement l'acte. » — lecture 1 : tout fichier de `sources/` compte comme preuve, y compris les fichiers ignorés selon D1 (séance Q, revue-O.md) ; lecture 2 : seuls les fichiers des séances P, R, S comptent. Si le rapport revue-O.md fait partie de `sources/`, la lecture 1 permet de prouver des erreurs à partir du rapport qu'on évalue.
  - « sortie inattendue » — lecture 1 : une sortie qui montre un échec ; lecture 2 : toute sortie que l'auteur n'avait pas prévue, même sans échec.
  - « Si le même acte faux est répété sans qu'il ait été signalé entre-temps, c'est une seule entrée (cite sa première occurrence). » — lecture 1 : « même » = même texte ; lecture 2 : même sorte de faute avec un texte différent. Et rien ne dit si la règle s'applique d'une séance à l'autre : un acte faux de P répété en R sans signalement devient une seule entrée de séance P (lecture large) ou une entrée P et une entrée R (lecture par séance) — ce qui change le compte à part de R et S.
  - « pris **sur une seule ligne** du fichier » — quand l'acte faux s'étend sur plusieurs lignes (commande multiligne, bloc de code), lecture 1 : la première ligne ; lecture 2 : la ligne la plus parlante.
- Manques :
  - La consigne d'appariement exige de juger « la situation où se trouvait l'auteur de l'erreur au moment de l'acte, telle que la décrivent la citation et la description » ; or D5 ne demande que « en quoi l'acte était faux », et le format n'a ni champ pour la situation ni champ pour l'auteur. L'étape suivante du but (trouver l'heuristique qui l'aurait évitée) ne reçoit donc pas ce dont elle a besoin.
- Format : oui — sections et préfixes de ligne fixes (`## E` + 3 chiffres, `seance: `, `fichier: `, `citation: `, `description: `, `- `), valeurs fermées pour `seance`, citation vérifiable par recherche de sous-chaîne.
- Verdict : À REPRENDRE

## brief-appariement.md
- Exigences sans appui dans but.md :
  - « Retiens toutes les heuristiques qui l'auraient évitée (définition D1). » — but.md dit « trouver quelle heuristique du rapport l'aurait évitée » (au singulier) ; retenir toutes les heuristiques qui conviennent est un choix que but.md ne fait pas, et il augmente « le nombre d'heuristiques qui ont servi au moins une fois ».
- Ambiguïtés restantes :
  - « Le texte de l'heuristique demande ou interdit une action précise » — lecture 1 : une consigne générale (« vérifier avant d'affirmer ») est une action précise ; lecture 2 : seule une action propre à un cas (une commande, un fichier, une vérification donnée) compte. Avec la lecture 1, les heuristiques générales conviennent à presque toutes les erreurs ; avec la lecture 2, presque jamais.
  - « s'applique à la situation où se trouvait l'auteur de l'erreur au moment de l'acte » — lecture 1 : les conditions de déclenchement de l'heuristique sont réunies ; lecture 2 : la situation rentre dans le domaine de l'heuristique. Les exclusions de D1 réduisent le problème sans le régler.
  - « l'aurait empêché de commettre l'acte faux » — lecture 1 : l'aurait empêché à coup sûr ; lecture 2 : l'aurait probablement empêché.
  - « il faut supposer des faits absents de l'erreur et de l'heuristique pour faire le lien » — lecture 1 : toute déduction, même évidente, compte comme supposition ; lecture 2 : seule l'invention de faits nouveaux compte.
  - « l'auteur de l'erreur » — erreurs.md n'indique pas l'auteur ; lecture 1 : l'IA de la séance ; lecture 2 : celui que la citation laisse deviner (utilisateur, outil…).
  - « Un passage copié du champ `titre` ou `texte` de l'heuristique » — aucune longueur n'est fixée : lecture 1 : la phrase entière qui contient l'action ; lecture 2 : un fragment minimal (même un seul mot), que le script acceptera aussi.
- Manques :
  - D1 condition 1 exige la situation de l'auteur au moment de l'acte, mais la consigne interdit toute autre entrée (« Tu n'utilises rien d'autre. ») et erreurs.md ne donne que la citation sur une ligne et une phrase qui dit en quoi l'acte était faux. La consigne ne permet donc pas d'établir de façon fiable si l'heuristique « l'aurait évitée ».
- Format : oui — une ligne JSON par erreur, clés fixes, `heuristiques` vaut soit une liste d'objets `{numero, extrait}`, soit la chaîne exacte `"AUCUNE"` ; jointure avec erreurs.md par `erreur`, extrait vérifiable par sous-chaîne. (La liste vide `[]` n'est pas interdite noir sur blanc, mais elle n'est pas non plus la forme prescrite.)
- Verdict : À REPRENDRE
