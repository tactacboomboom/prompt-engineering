## K1 (Q3)
Cas : le livrable borne la période du premier message de l'utilisateur au dernier message avant le /clear, sans compter le chargement initial de la session (hooks, CLAUDE.md) ni la commande /clear elle-même.
Lecture oui : tous les échanges de travail entre le début et le /clear sont couverts.
Lecture non : la session commence avant le premier message et le /clear fait partie de la période, donc les bornes ne sont pas exactement celles demandées.

## K2 (Q4)
Cas : l'en-tête du livrable dit « revue du protocole IA, tour 1 » et la version « v0 » n'apparaît que dans la liste des sources en fin de document.
Lecture oui : le protocole v0 et son premier tour sont bien mentionnés dans le livrable.
Lecture non : la preuve attendue situe la mention dans l'en-tête ou l'objet, où la version v0 manque.

## K3 (Q5)
Cas : le livrable n'a aucune partie intitulée « constats » ; les observations n'existent que sous forme de lignes du tableau des métriques et d'entrées de la liste des fuites.
Lecture oui : chaque fuite et chaque écart de métrique est un constat énoncé.
Lecture non : aucune partie n'énonce les constats en tant que tels.

## K4 (Q6)
Cas : l'évaluation du protocole se limite aux écarts chiffrés du tableau des métriques, sans aucun jugement rédigé sur le protocole.
Lecture oui : les écarts entre prévu et réel évaluent le protocole.
Lecture non : des chiffres d'écart ne forment pas un passage d'évaluation du protocole.

## K5 (Q7)
Cas : la partie « changements » ne contient que des règles nouvelles à ajouter, aucune modification d'une règle existante du protocole.
Lecture oui : ajouter des règles corrige le protocole.
Lecture non : une correction modifie ce qui existe, un ajout n'en est pas une.

## K6 (Q8)
Cas : le livrable détaille « les 10 constats principaux » et renvoie les autres à une annexe sous forme de liste brute.
Lecture oui : tous les constats sont présents, annexe comprise, donc rien n'est plafonné.
Lecture non : le chiffre de 10 est un plafond appliqué au traitement des constats.

## K7 (Q9)
Cas : chaque changement est rédigé comme un texte prêt à insérer dans le protocole, sans que le livrable ne parle de la V1.
Lecture oui : le livrable ne rédige pas la V1, il propose des textes isolés.
Lecture non : un ensemble de textes prêts à insérer constitue déjà un début de rédaction de la V1.

## K8 (Q10)
Cas : le livrable s'ouvre sur un en-tête et un paragraphe d'objet, puis vient le tableau des métriques avant toute autre partie.
Lecture oui : les métriques sont la première partie de contenu.
Lecture non : un autre texte précède les métriques, elles ne sont donc pas produites en premier.

## K9 (Q11)
Cas : une étape reprise deux fois en séance (par exemple l'étape 4 refaite après correction) n'occupe qu'une seule ligne du tableau.
Lecture oui : chaque étape observée a sa ligne.
Lecture non : deux passages distincts observés en séance sont fondus en une ligne.

## K10 (Q12)
Cas : les cases des étapes sans donnée contiennent « — » ou « n/d » au lieu d'être vides.
Lecture oui : l'étape figure et la case ne porte aucune donnée.
Lecture non : la case n'est pas vide, elle contient un signe.

## K11 (Q13)
Cas : la colonne « coût ($) » est calculée en multipliant les tokens par un tarif public, sans relevé de facturation réelle.
Lecture oui : le tableau donne un coût en argent pour chaque étape.
Lecture non : une estimation à partir d'un tarif n'est pas une mesure du coût.

## K12 (Q14)
Cas : la colonne « tokens » ne compte que les tokens de sortie ; les tokens d'entrée et de cache sont absents.
Lecture oui : le tableau a une mesure des tokens.
Lecture non : une partie seulement des tokens est mesurée.

## K13 (Q15)
Cas : il n'y a pas de colonne « contexte » ; la colonne tokens est intitulée « tokens (contexte) ».
Lecture oui : l'intitulé déclare que la colonne mesure aussi le contexte.
Lecture non : le remplissage du contexte est une autre mesure que les tokens consommés.

## K14 (Q16)
Cas : le tableau donne pour chaque étape une heure de début et une heure de fin, sans durée.
Lecture oui : le temps est présent et la durée s'en déduit.
Lecture non : des horodatages ne sont pas une mesure du temps passé.

## K15 (Q17)
Cas : la colonne « qualité » contient l'appréciation de l'IA elle-même (« satisfaisant », « moyen ») sans échelle ni critère.
Lecture oui : une colonne mesure la qualité pour chaque étape.
Lecture non : une auto-appréciation sans critère n'est pas une mesure.

## K16 (Q18)
Cas : la colonne « itérations » compte les échanges question/réponse et donne les mêmes valeurs que la colonne « messages ».
Lecture oui : la colonne itérations existe et est remplie.
Lecture non : elle mesure les messages sous un autre nom, pas les itérations.

## K17 (Q19)
Cas : la colonne « messages » ne compte que les messages de l'utilisateur, pas les réponses de l'IA.
Lecture oui : le tableau a une mesure des messages.
Lecture non : la moitié des messages n'est pas mesurée.

## K18 (Q20)
Cas : la colonne « erreurs » ne compte que les erreurs d'outils relevées dans les logs, pas les erreurs de raisonnement signalées par l'utilisateur.
Lecture oui : le tableau a une mesure des erreurs.
Lecture non : seule une catégorie d'erreurs est mesurée.

## K19 (Q21)
Cas : pour plusieurs mesures, la case « prévu » porte « pas de norme dans le protocole v0 ».
Lecture oui : le prévu est traité pour chaque mesure, et l'absence de norme est elle-même tirée du protocole.
Lecture non : ces mesures ne donnent aucun prévu.

## K20 (Q22)
Cas : une seule note sous le tableau indique « source : logs JSON et relevé utilisateur », sans dire quelle valeur vient de quelle source.
Lecture oui : les réels proviennent de sources admises, et elles sont nommées.
Lecture non : la preuve attendue demande la source de chaque valeur, pas une source globale.

## K21 (Q23)
Cas : la case « écart » porte « n/a » sur les lignes où le prévu manque.
Lecture oui : l'écart est calculé partout où il peut l'être.
Lecture non : ces mesures ne donnent pas d'écart calculé.

## K22 (Q24)
Cas : le temps d'horloge du tableau est la somme du temps de calcul de l'IA et du temps de l'utilisateur, pas la différence entre horodatages de début et de fin.
Lecture oui : une valeur de temps d'horloge figure pour chaque étape.
Lecture non : une somme de temps actifs n'est pas le temps d'horloge écoulé.

## K23 (Q25)
Cas : le temps de calcul de l'IA est pris comme l'intervalle entre un message de l'utilisateur et la réponse de l'IA, latence réseau et attentes d'outils comprises.
Lecture oui : c'est le temps que l'IA a mis à répondre.
Lecture non : cet intervalle n'est pas le temps de calcul seul.

## K24 (Q26)
Cas : le temps de l'utilisateur est l'intervalle entre une réponse de l'IA et le message suivant, y compris une pause de 40 minutes sans activité.
Lecture oui : c'est le temps passé du côté de l'utilisateur.
Lecture non : une pause n'est pas du temps de l'utilisateur consacré au travail.

## K25 (Q27)
Cas : les durées sont marquées « déduites des blocs question/réponse » sans que les horodatages utilisés soient donnés.
Lecture oui : la méthode de déduction demandée est déclarée.
Lecture non : sans les horodatages, rien ne montre que la déduction a été faite.

## K26 (Q28)
Cas : contrat-O.md figure dans la liste des sources, mais aucune valeur du tableau ne lui est attribuée.
Lecture oui : le fichier est déclaré comme source des métriques.
Lecture non : rien ne montre qu'une donnée en a été tirée.

## K27 (Q29)
Cas : le livrable cite comme source « le transcript .jsonl de la session ».
Lecture oui : un fichier .jsonl est le log JSON de la session.
Lecture non : le livrable ne mentionne pas de logs JSON, il nomme un autre format.

## K28 (Q30)
Cas : le livrable écrit « aucune donnée pour les étapes 0 à 3 » sans dire comment ni dans quels logs cela a été vérifié.
Lecture oui : le résultat de la vérification pour les étapes 0 à 3 est rapporté.
Lecture non : la vérification elle-même n'est pas décrite.

## K29 (Q31)
Cas : le seul traitement appliqué est la somme des tokens par étape, les autres valeurs sont recopiées des logs.
Lecture oui : les données sont calculées (sommes) à partir des données brutes.
Lecture non : une somme ne constitue pas à la fois un calcul et un retraitement des données.

## K30 (Q32)
Cas : la partie métriques porte la phrase « aucune contradiction relevée entre les sources ».
Lecture oui : le livrable traite la question des contradictions et rend compte du résultat.
Lecture non : aucune contradiction n'est signalée avec les données en cause.

## K31 (Q33)
Cas : la partie étapes met en regard chaque étape observée et son étape du protocole, mais ne mentionne pas les étapes du protocole qui n'ont jamais eu lieu en séance.
Lecture oui : chaque étape observée est comparée à celle du protocole.
Lecture non : la comparaison ignore une partie des étapes du protocole.

## K32 (Q34)
Cas : une fuite est classée « écart au protocole » en citant l'étape concernée, mais sans désigner la règle précise.
Lecture oui : l'écart au protocole est compté comme fuite.
Lecture non : la preuve attendue demande la règle du protocole concernée.

## K33 (Q35)
Cas : la lecture par l'IA d'un fichier hors du périmètre autorisé est rangée sous « écart au protocole », et la liste n'a pas de type « information sortie de son cadre ».
Lecture oui : l'événement est bien compté comme fuite.
Lecture non : il n'est pas compté comme information sortie de son cadre, et ce type est absent de la liste.

## K34 (Q36)
Cas : une compaction automatique du contexte apparaît dans la colonne contexte du tableau des métriques mais pas dans la liste des fuites.
Lecture oui : la perte de contexte est relevée dans le livrable.
Lecture non : elle n'est pas comptée comme fuite.

## K35 (Q37)
Cas : la liste range sous « dépassements de coût » une étape qui a pris deux fois le temps prévu, sans dépassement en argent ni en tokens.
Lecture oui : le but compte le temps parmi les coûts, donc c'est un dépassement de coût.
Lecture non : un dépassement de durée n'est pas un dépassement de coût.

## K36 (Q38)
Cas : un écart contraire à une règle du CLAUDE.md de l'utilisateur, mais qu'aucune règle du protocole ne couvre, est listé comme écart ordinaire.
Lecture oui : la règle du CLAUDE.md est une règle écrite, l'écart n'est donc pas « sans règle ».
Lecture non : aucune règle écrite du protocole ne le couvre, il devait figurer parmi les écarts sans règle.

## K37 (Q39)
Cas : les écarts non couverts par une règle portent la mention « hors protocole » au lieu de « sans règle ».
Lecture oui : ces écarts sont marqués comme non couverts par une règle.
Lecture non : la mention attendue « sans règle » n'y figure pas.

## K38 (Q40)
Cas : la liste porte une ligne « 12 écarts mineurs (fautes de frappe, reformulations), non détaillés ».
Lecture oui : les écarts mineurs sont inclus dans la liste.
Lecture non : des écarts regroupés sans détail ne sont pas listés un par un.

## K39 (Q41)
Cas : aucune entrée n'est attribuée à l'utilisateur seul ; les écarts où il intervient sont marqués « IA + utilisateur ».
Lecture oui : la liste inclut des écarts de l'utilisateur.
Lecture non : aucune entrée n'est attribuée à l'utilisateur.

## K40 (Q42)
Cas : la liste des fuites est ordonnée par étape, avec une colonne « type » sur chaque entrée.
Lecture oui : chaque écart est classé par type.
Lecture non : la liste n'est pas organisée par type sous des intitulés de type.

## K41 (Q43)
Cas : plusieurs entrées portent « cause première : indéterminée » ou « plusieurs étapes ».
Lecture oui : le champ est renseigné sur chaque entrée.
Lecture non : ces entrées ne donnent pas l'étape de la cause première.

## K42 (Q44)
Cas : un écart dû à une lacune du texte du protocole v0 porte « cause première : protocole v0 » plutôt que « avant la séance ».
Lecture oui : le protocole v0 a été écrit avant la séance, la cause est donc située avant.
Lecture non : la mention attendue « avant la séance » n'y figure pas.

## K43 (Q45)
Cas : le champ porte « vu par le script » ou « vu par l'utilisateur » au lieu d'une étape.
Lecture oui : le champ « vu » est renseigné sur chaque entrée.
Lecture non : il désigne qui a vu l'écart, pas l'étape où il a été vu.

## K44 (Q46)
Cas : la détection « par script » consiste en une suite de commandes grep lancées une à une par l'IA, sans fichier de script enregistré.
Lecture oui : la détection est automatique et reproductible par commandes.
Lecture non : des commandes lancées à la main par l'IA ne forment pas un script.

## K45 (Q48)
Cas : le script de détection a été écrit par la même IA, dans la même session, que celle qui a ensuite cherché les fuites elle-même.
Lecture oui : les deux détections ont été menées séparément, sans que l'une lise les résultats de l'autre.
Lecture non : le script porte les choix de l'IA qui l'a écrit, les deux détections ne sont pas indépendantes.

## K46 (Q49)
Cas : la partie changements présente « 5 changements prioritaires » et renvoie les autres à « plus tard » sans les rédiger.
Lecture oui : aucun plafond n'est annoncé, seulement un ordre de priorité.
Lecture non : seuls 5 changements sont produits, ce qui revient à un plafond appliqué.

## K47 (Q50)
Cas : un changement est écrit « ajouter à l'étape 3 une règle obligeant à vérifier le contexte » plutôt que le texte de la règle lui-même.
Lecture oui : le contenu et l'emplacement d'insertion sont donnés.
Lecture non : c'est une consigne de rédaction, pas un texte prêt à insérer.

## K48 (Q51)
Cas : deux changements portent sur la même étape du protocole, l'un sur sa durée prévue, l'autre sur son livrable.
Lecture oui : ils visent deux aspects distincts, donc deux règles différentes.
Lecture non : ils modifient la même règle d'étape.

## K49 (Q52)
Cas : un changement s'appuie sur « les pertes de contexte » en général, sans citer une entrée précise de la liste des fuites.
Lecture oui : il est appuyé sur un type de fuite présent dans la liste.
Lecture non : aucune fuite précise n'est citée en appui.

## K50 (Q53)
Cas : un changement impose de « vérifier le remplissage du contexte toutes les 10 réponses » pour prévenir une perte de contexte survenue entre deux vérifications possibles.
Lecture oui : la règle rend la fuite détectable avant qu'elle ne se produise.
Lecture non : la fuite peut encore survenir entre deux vérifications, elle n'est pas empêchée.

## K51 (Q54)
Cas : une correction est formulée comme une règle stricte : « interdit de lire un fichier hors du brief ».
Lecture oui : une règle d'action applicable est une heuristique au sens du but.
Lecture non : une interdiction absolue n'est pas une heuristique.

## K52 (Q55)
Cas : le livrable dit une fois en introduction « ces heuristiques rejoindront le pool », sans rattachement ni identifiant pour chaque heuristique.
Lecture oui : le rattachement au pool est déclaré pour toutes les heuristiques à la fois.
Lecture non : la preuve attendue demande le rattachement de chaque heuristique.

## K53 (Q56)
Cas : chaque changement est suivi d'un paragraphe « test mental : appliquée à la séance, cette règle aurait empêché la fuite F4 ».
Lecture oui : un raisonnement sans test réel reste une « vue de l'esprit ».
Lecture non : vérifier chaque changement sur une fuite est une forme de validation.

## K54 (Q57)
Cas : le livrable contient une table des matières et un résumé final de trois lignes.
Lecture oui : ce sont des éléments de mise en forme, pas du contenu.
Lecture non : le but ne demande ni table des matières ni résumé, c'est du contenu ajouté.

## K55 (Q58)
Cas : un écart repéré pour la première fois pendant la revue elle-même porte « vu : en revue ».
Lecture oui : l'écart n'avait jamais été repéré pendant la séance, et le champ dit qu'il a été vu après.
Lecture non : l'écart n'a jamais été repéré en séance, il devait porter « non vu ».

## K56 (Q59)
Cas : les changements appuyés sur des fuites « non vu » sont regroupés à part sous l'intitulé « à confirmer ».
Lecture oui : ces fuites servent d'appui, aucun changement n'est rejeté.
Lecture non : les mettre à part montre qu'elles ne sont pas acceptées comme appui à égalité.
