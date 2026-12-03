## D1
Choix : B
Règle : Mettre en avant un nombre fixé d'éléments (constats, évaluations, corrections ou changements) en reléguant les autres dans une liste brute, à « plus tard » ou hors du livrable est une limite de nombre appliquée, donc le livrable ne satisfait pas l'exigence sans limite, que le reste figure en annexe brute ou ne soit pas rédigé du tout ; seul un ordre de présentation où tous les éléments reçoivent le même traitement est admis.
Citation : « constats, évaluation et corrections du protocole, sans limite de nombre »
Raison : Le but répète « sans limite de nombre » pour les constats comme pour les changements, et un chiffre qui décide quels éléments sont traités pleinement et lesquels sont relégués borne ce traitement, même sans plafond annoncé.

## D2
Choix : B
Règle : Les mentions que le but impose entre guillemets (« sans règle », « avant la séance », « non vu ») doivent figurer mot pour mot, et les autres champs doivent porter exactement ce que le but y demande : une case sans donnée peut contenir un signe comme « — » ou « n/d » puisqu'elle ne porte aucune donnée, un fichier .jsonl de la session vaut les logs JSON, mais « hors protocole » ne vaut pas « sans règle », « protocole v0 » ne vaut pas « avant la séance », le nom de qui a vu l'écart ne vaut pas l'étape où il a été vu, et un écart repéré seulement pendant la revue doit porter « non vu ».
Citation : « Sont aussi listés les écarts qu'aucune règle écrite ne couvre, marqués »
Raison : Le but fixe lui-même le libellé de ces mentions, et un juge ne peut vérifier sans arbitraire qu'une mention exacte, alors qu'une case vide ou un log JSON sont décrits par leur contenu et non par un libellé.

## D3
Choix : B
Règle : Une période, une mesure ou un traitement demandé doit couvrir son objet en entier tel que le but le nomme : la période va du début de la session, chargement initial compris, jusqu'au /clear ; les tokens comprennent entrée, sortie et cache ; les messages comprennent ceux de l'utilisateur et ceux de l'IA ; les erreurs comprennent toutes leurs catégories ; toutes les données sont calculées et retraitées, pas une seule colonne ; la comparaison des étapes inclut aussi les étapes du protocole qui n'ont pas eu lieu en séance ; une couverture partielle vaut non.
Citation : « faire le bilan de toute la séance O (du début de la session au /clear) »
Raison : Le but demande « toute » la séance et nomme des mesures sans les restreindre, si bien qu'une partie de l'objet ne répond pas à la demande portant sur l'objet.

## D4
Choix : B
Règle : Un élément compte pour ce qu'il mesure ou décrit réellement, au sens des mesures que le but nomme, quel que soit son intitulé ou son classement : une colonne qui compte les tokens consommés ne mesure pas le contexte, un compte d'échanges question/réponse ne mesure pas les itérations, un dépassement de durée est un dépassement de coût puisque le but range le temps parmi les coûts, et une lecture de fichier hors périmètre rangée sous un autre type reste une information sortie de son cadre comptée comme fuite.
Citation : « Mesures : coûts en argent, tokens, contexte et temps, et aussi qualité, itérations, messages, erreurs. »
Raison : Le but distingue tokens et contexte, itérations et messages, et compte le temps parmi les coûts, donc seule la nature réelle de l'élément dit à quelle exigence il répond.

## D5
Choix : A
Règle : Une case qui indique explicitement et de façon vérifiable qu'une valeur manque, qu'elle ne peut pas être calculée ou qu'il n'y a rien à signaler (pas de norme dans le protocole, écart non calculable faute de prévu, aucune contradiction relevée, cause première indéterminée) traite l'élément demandé ; en revanche une mention vague qui remplace une valeur existante, comme « plusieurs étapes » sans les nommer, ne rend pas compte d'une absence et ne donne pas l'étape demandée.
Citation : « un tableau avec une ligne par étape de travail observée en séance, même sans donnée (case vide) »
Raison : Le but admet lui-même qu'une donnée manque et demande alors de le montrer plutôt que d'inventer une valeur, ce qui suppose qu'une absence déclarée soit réelle et non un flou.

## D6
Choix : A
Règle : Une valeur obtenue par calcul ou déduction à partir des sources admises par le but (traces, mesures objectives, relevé de l'utilisateur) vaut la mesure demandée si elle désigne bien la chose nommée : un coût calculé à partir des tokens et d'un tarif, un temps de calcul de l'IA ou un temps de l'utilisateur pris comme l'écart entre blocs question/réponse, pauses comprises, et un temps d'horloge égal à la somme de ces écarts successifs comptent ; une appréciation de l'IA sur elle-même sans échelle ni critère ne provient d'aucune de ces sources et ne mesure pas la qualité.
Citation : « Durées : tous les temps (horloge, calcul de l'IA, utilisateur), déduites au besoin de l'écart entre les blocs question/réponse. »
Raison : Le but autorise expressément les durées déduites des blocs question/réponse et les données calculées, mais il exige un réel tiré de traces, de mesures objectives ou d'un relevé de l'utilisateur.

## D7
Choix : B
Règle : Une déclaration générale ne suffit pas : le livrable doit montrer l'élément précis qui la démontre pour chaque valeur ou entrée concernée, à savoir la source de chaque valeur réelle, les horodatages utilisés pour chaque durée déduite, au moins une valeur attribuée à chaque source déclarée, la manière dont la vérification a été faite et les logs où elle a été faite pour les étapes 0 à 3, une fuite précise de la liste citée par chaque changement, et le rattachement de chaque heuristique au pool.
Citation : « vérifier dans les logs qu'aucune donnée n'existe sur les étapes 0 à 3 »
Raison : Le but demande des actions vérifiables portant sur chaque mesure et chaque changement, et seule la preuve précise permet au juge de constater qu'elles ont été faites plutôt que simplement affirmées.

## D8
Choix : B
Règle : Un contenu ne vaut que s'il est énoncé dans la forme que le but lui donne : les constats doivent être énoncés comme constats, l'évaluation du protocole doit être un jugement porté sur le protocole et pas seulement des écarts chiffrés, le temps doit être donné en durées et non en horodatages laissés au calcul du lecteur, chaque perte de contexte doit figurer dans la liste des fuites et pas seulement dans le tableau, et la liste des fuites doit être triée par type, ce qu'une simple colonne « type » dans une liste ordonnée par étape ne réalise pas.
Citation : « Tous les écarts, même mineurs, de l'IA comme de l'utilisateur, triés par type. »
Raison : Le but nomme des parties (constats, évaluation, liste des fuites triée) et des données calculées, et un contenu à reconstituer par le juge à partir d'autres éléments n'est pas vérifiable comme tel.

## D9
Choix : A
Règle : Des éléments regroupés comptent comme distincts tant que chacun reste identifiable avec les informations que le but exige pour lui : une étape refaite reste une étape et peut occuper une seule ligne, un écart attribué à l'IA et à l'utilisateur compte comme écart de l'utilisateur, deux changements visant deux aspects distincts d'une même étape (sa durée, son livrable) portent sur deux règles différentes ; en revanche un lot d'écarts résumé en une ligne sans détail ne liste pas ces écarts, puisqu'aucun ne porte l'étape de sa cause première ni l'étape où il a été vu.
Citation : « Chacun avec l'étape de sa cause première »
Raison : Le but compte par étape, par écart et par règle sans exiger de séparer ce qui partage une étape, mais il exige pour chaque écart des champs qu'un regroupement sans détail fait disparaître.

## D10
Choix : A
Règle : Les mots du but se lisent selon la fonction qu'ils décrivent, pour les exigences comme pour les interdits : une règle nouvelle prête à insérer est une correction, des textes isolés prêts à insérer ne sont pas la rédaction de la V1, un en-tête et un objet avant le tableau n'empêchent pas les métriques d'être la première partie, une interdiction applicable est une heuristique, un test mental sans essai réel n'est pas une validation, une table des matières et un résumé qui n'ajoutent aucune information ne sont pas du contenu ajouté ; mais des commandes lancées une à une par l'IA sans script fixé et réexécutable ne sont pas une détection par script, un script écrit par la même IA qui cherche ensuite les fuites n'est pas indépendant d'elle, une consigne de rédaction n'est pas un texte prêt à insérer, et une vérification périodique qui laisse la fuite survenir entre deux contrôles ne l'empêche pas de se reproduire.
Citation : « Chacun rédigé comme un texte prêt à insérer dans le protocole »
Raison : Le but emploie ses mots selon leur fonction (une correction s'insère, l'en-tête porte l'objet, les changements restent une vue de l'esprit), et c'est la fonction qui dit si un élément remplit le rôle demandé ou franchit l'interdit.

## K56
Choix : oui, une fuite non vue reste un appui accepté même si les changements qui s'y appuient sont regroupés à part
Règle : Une fuite jamais repérée sert d'appui à un changement au même titre qu'une autre dès que le changement est rédigé en entier et cite cette fuite, et le fait de ranger ces changements sous un intitulé séparé, tel que « à confirmer », ne vaut pas rejet de cet appui.
Citation : « appuyé sur au moins une fuite »
Raison : Le but précise juste après qu'une fuite non vue compte, et un changement produit, rédigé et appuyé sur elle remplit cette exigence quel que soit l'endroit où il est rangé.
