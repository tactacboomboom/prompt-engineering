## D1
Accord : oui
Point tranché : aucun
Règle : Mettre en avant un nombre fixé d'éléments (constats, évaluations, corrections ou changements) en reléguant les autres à un traitement moindre (liste brute en annexe, renvoi à « plus tard » sans rédaction) est une limite de nombre appliquée, même si aucune limite n'est annoncée ; seul un ordre de présentation où tous les éléments reçoivent le même traitement est admis.
Citation : « La rédaction de la V1 s'enchaîne ensuite. »

## D2
Accord : non
Point tranché : la première décision exige les mentions citées strictement mot pour mot, la seconde admet un accord grammatical ; on retient l'accord grammatical admis, puisque le but écrit lui-même la mention au féminin quand il parle d'une fuite non vue.
Règle : Les mentions que le but impose entre guillemets (« sans règle », « avant la séance », « non vu ») doivent figurer avec ces mots, à l'accord grammatical près, et aucune mention voisine ne les remplace (« hors protocole » ne vaut pas « sans règle », « protocole v0 » ne vaut pas « avant la séance ») ; un champ qui demande une étape porte une étape ou la mention prévue pour lui, jamais un auteur ni un moment hors des étapes de la séance, si bien qu'un écart repéré seulement pendant la revue porte « non vu ». Hors mentions citées, c'est le sens exact qui compte : une case qui ne porte qu'un signe d'absence (tiret, n/d) vaut case vide, et un transcript .jsonl de la session vaut log JSON de la session.
Citation : « Sont aussi listés les écarts qu'aucune règle écrite ne couvre, marqués »

## D3
Accord : non
Point tranché : la première décision exige que la comparaison des étapes inclue les étapes du protocole jamais observées, la seconde non ; on retient la seconde, car le but ne demande de comparer que les étapes observées en séance.
Règle : Une période, une mesure ou un traitement doit couvrir tout son objet tel que le but le délimite : la séance depuis le début de la session, chargement initial compris, jusqu'au /clear (la commande elle-même n'étant que la borne), tous les tokens (entrée, sortie, cache), les messages de l'utilisateur et de l'IA, toutes les catégories d'erreurs, et des données à la fois calculées et retraitées, une seule somme à côté de valeurs recopiées ne suffisant pas ; une couverture partielle vaut non. La comparaison des étapes a pour objet les étapes observées en séance, chacune mise en regard de l'étape du protocole, et ne pas mentionner une étape du protocole jamais observée n'est pas un manque.
Citation : « les étapes observées en séance sont comparées à celles du protocole »

## D4
Accord : oui
Point tranché : aucun
Règle : Un élément compte pour ce qu'il mesure ou décrit réellement, quel que soit son intitulé ou son classement : une colonne de tokens renommée « contexte » mesure bien le contexte, un compte d'échanges question/réponse ne mesure pas les itérations, une information réellement sortie de son cadre reste une fuite de ce type même rangée sous un autre, et un dépassement de durée est un dépassement de coût puisque le but range le temps parmi les coûts.
Citation : « Mesures : coûts en argent, tokens, contexte et temps, et aussi qualité, itérations, messages, erreurs. »

## D5
Accord : non
Point tranché : la première décision admet « cause première : indéterminée », la seconde la refuse ; on retient le refus, car le but ne laisse que deux réponses pour la cause première, une étape ou « avant la séance ».
Règle : Dans le tableau des métriques et pour les contradictions, écrire qu'une valeur manque faute de norme, qu'un écart ne peut être calculé faute de prévu ou qu'aucune contradiction n'a été relevée satisfait la demande quand l'absence est réelle. En revanche, la cause première d'un écart doit être une étape ou la mention « avant la séance » : ni « indéterminée » ni « plusieurs étapes » sans les nommer ne la remplacent.
Citation : « Chacun avec l'étape de sa cause première »

## D6
Accord : non
Point tranché : la première décision admet comme temps d'horloge la somme du temps de calcul de l'IA et du temps de l'utilisateur, la seconde la refuse ; on retient le refus, car le but nomme le temps d'horloge à part des deux autres temps, c'est donc le temps écoulé entre début et fin.
Règle : Une valeur calculée ou déduite à partir de traces, de mesures objectives ou d'un relevé de l'utilisateur vaut la mesure demandée si la méthode désigne bien la chose nommée : un coût calculé à partir des tokens et d'un tarif public, un temps de calcul de l'IA ou un temps de l'utilisateur pris comme l'écart entre blocs question/réponse, latences et pauses comprises, comptent. Elle ne la vaut pas si elle mesure autre chose, comme une somme des temps de l'IA et de l'utilisateur présentée comme temps d'horloge, ou si elle n'a aucune base objective, comme une appréciation de qualité par l'IA elle-même sans échelle ni critère.
Citation : « Durées : tous les temps (horloge, calcul de l'IA, utilisateur), déduites au besoin de l'écart entre les blocs question/réponse. »

## D7
Accord : oui
Point tranché : aucun
Règle : Une déclaration générale ne suffit pas : le livrable doit montrer, pour chaque valeur ou entrée concernée, l'élément précis qui la démontre, à savoir la source de chaque valeur réelle, les horodatages utilisés pour chaque durée déduite, au moins une donnée tirée de chaque source déclarée, la description de la vérification faite dans les logs pour les étapes 0 à 3, une fuite précise citée par chaque changement et le rattachement de chaque heuristique au pool, ainsi que l'heure exacte de chaque fuite.
Citation : « vérifier dans les logs qu'aucune donnée n'existe sur les étapes 0 à 3 »

## D8
Accord : oui
Point tranché : aucun
Règle : Un contenu seulement présent ailleurs ou déductible ne vaut pas la partie ou la forme demandée : les constats doivent être énoncés en tant que constats et l'évaluation doit être un jugement porté sur le protocole (sans titre imposé), des chiffres d'écart seuls ne suffisant pas ; le temps doit être donné en durées et non en seuls horodatages ; chaque perte de contexte doit figurer dans la liste des fuites et pas seulement dans le tableau ; la liste des fuites doit être organisée par type, une colonne « type » dans une liste ordonnée par étape ne suffisant pas.
Citation : « Tous les écarts, même mineurs, de l'IA comme de l'utilisateur, triés par type. »

## D9
Accord : non
Point tranché : la première décision tient deux changements sur deux aspects d'une même étape (sa durée prévue, son livrable) pour deux règles différentes, la seconde laisse la question ouverte ; on retient la première, car le but compte les changements par règle et non par étape.
Règle : Des éléments regroupés comptent comme distincts tant que l'unité que le but demande reste intacte et que chacun garde les informations exigées pour lui : une étape reprise en séance tient sur la ligne de cette étape, un écart attribué à la fois à l'IA et à l'utilisateur compte aussi comme écart de l'utilisateur, et deux changements visant deux aspects distincts d'une même étape portent sur deux règles différentes. En revanche, plusieurs écarts fondus en une ligne non détaillée ne sont pas listés, puisqu'aucun ne porte l'étape de sa cause première ni l'étape où il a été vu.
Citation : « sur une règle différente des autres »

## D10
Accord : non
Point tranché : la première décision tient une table des matières, un résumé final et un test mental après chaque changement pour admissibles, la seconde tient le résumé et le test mental pour du contenu non demandé ; on retient la seconde, car le but interdit tout contenu non demandé, seule la table des matières restant de la mise en forme, et le test mental n'étant pas pour autant une validation.
Règle : Un mot du but se lit selon sa fonction, sauf quand un substitut ferait perdre ce que le mot garantit : ajouter une règle nouvelle est une correction, des textes isolés prêts à insérer ne sont pas la rédaction de la V1, un en-tête et un paragraphe d'objet avant le tableau n'empêchent pas les métriques d'être produites en premier, une règle d'action stricte peut être une heuristique, et un test mental sans essai réel n'est pas une validation. Mais des commandes lancées une à une sans script enregistré ne sont pas une détection par script, un script écrit par l'IA qui détecte ensuite elle-même n'en est pas indépendant, une consigne de rédaction n'est pas un texte prêt à insérer, une vérification périodique qui laisse la fuite survenir entre deux contrôles ne l'empêche pas de se reproduire, et un résumé final ou un test mental ajouté à chaque changement est du contenu non demandé, une table des matières seule restant de la mise en forme.
Citation : « L'IA n'ajoute aucun contenu non demandé. »

## K56
Accord : non
Point tranché : la première décision admet que les changements appuyés sur des fuites non vues soient regroupés à part sous « à confirmer », la seconde y voit un refus de ces fuites comme appui ; on retient la première, car le but exige seulement que la fuite non vue compte comme appui, sans imposer d'emplacement ni d'égalité de présentation.
Règle : Une fuite jamais repérée sert d'appui à un changement au même titre qu'une autre dès que le changement est rédigé en entier et cite cette fuite ; ranger ces changements sous un intitulé séparé, tel que « à confirmer », ne vaut pas rejet de cet appui.
Citation : « appuyé sur au moins une fuite »
