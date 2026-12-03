## Q3
Verdict : oui
Citation : « Période revue : du premier événement de la session, »
Raison : La période est bornée du premier événement (07:56:43, chargement initial compris) au /clear de 16:50:07, horodatages conformes aux traces.

## Q4
Verdict : oui
Citation : « Objet : bilan de toute la séance O, premier tour du protocole IA v0 »
Raison : L'objet nomme le protocole IA v0 et son premier tour.

## Q5
Verdict : oui
Citation : « 108 des 170 n'ont jamais été vus en séance (3.3). »
Raison : La partie 4 énonce des constats numérotés en tant que tels.

## Q6
Verdict : oui
Citation : « En l'état, le protocole n'est pas applicable tel quel »
Raison : La partie 5 porte un jugement explicite sur le protocole.

## Q7
Verdict : oui
Citation : « L'utilisateur tape lui-même la phrase d'intention. »
Raison : La partie 6 propose des corrections rédigées.

## Q8
Verdict : oui
Citation : « Les constats, l'évaluation et les corrections sont donnés sans limite de nombre. »
Raison : Aucun plafond n'est annoncé ni appliqué : tous les éléments reçoivent le même traitement.

## Q9
Verdict : oui
Citation : « La rédaction de la V1 du protocole vient après ce bilan : ce document n'en contient pas. »
Raison : La V1 est située après le bilan et n'y est pas rédigée.

## Q10
Verdict : oui
Citation : « ## 1. Métriques »
Raison : Les métriques sont la première partie, précédées seulement du titre et du paragraphe d'objet.

## Q11
Verdict : oui
Citation : « | Ouverture (daily) 07:56:43 → 08:42:01 | »
Raison : Le tableau a une ligne pour l'ouverture, chacune des étapes 0 à 10, la clôture et l'après-clôture.

## Q12
Verdict : oui
Citation : « une case de ligne d'étape vide signifie qu'il n'y a pas de donnée »
Raison : Les lignes sans donnée de qualité ou d'itérations (ouverture, après la clôture) figurent avec des cases vides.

## Q13
Verdict : oui
Citation : « R 15,18 $ attribués par calcul ; [J] 18,14 $ ; 2,96 $ non attribuables aux logs »
Raison : La colonne Coût en argent donne un coût par étape, calculé à partir des tokens et des tarifs.

## Q14
Verdict : oui
Citation : « R 33 036 908 (768 / 30 923 555 / 1 801 135 / 311 450) »
Raison : La colonne Tokens couvre les quatre catégories, et les valeurs recalculées depuis les CSV concordent.

## Q15
Verdict : oui
Citation : « R max 237 943 (119 %) ; É +97 943 »
Raison : La colonne Contexte donne le maximum par étape, conforme à usage.csv.

## Q16
Verdict : oui
Citation : « R 8 h 53 min 24 s ; [J] 8 h 53 min 27 s »
Raison : Le temps est mesuré en durées par étape.

## Q17
Verdict : oui
Citation : « P 100 % ; R 36/36 citations [T 09:21:25] ; É 0 »
Raison : La colonne Qualité donne des comptes objectifs par étape.

## Q18
Verdict : oui
Citation : « P 1 ; R 2 (sélection 09:55:31, liste refaite 09:59:07) ; É +1 »
Raison : La colonne Itérations compte les passes de production.

## Q19
Verdict : oui
Citation : « R 53 / 79 / 37 »
Raison : La colonne Messages compte l'utilisateur, l'IA et les automatiques, conformément au transcript.

## Q20
Verdict : oui
Citation : « outil 4 ; script 3 ; fuites 170, dont 18 nées avant la séance (108 non vues au total) »
Raison : La colonne Erreurs couvre les échecs d'outil, les fausses alertes de script et les fuites.

## Q21
Verdict : non
Citation : « seuil de séance 70 % = 140 000 (kernel C2) »
Raison : Des prévus ne viennent pas d'une norme du protocole (seuil du kernel de séance, estimations de séance) et d'autres, comme 1 passe par étape, sont donnés sans la norme dont ils proviennent.

## Q22
Verdict : non
Citation : « comptes objectifs tirés des scripts, agents ou fichiers de la séance »
Raison : La source des valeurs réelles de qualité n'est déclarée que globalement et manque pour plusieurs d'entre elles (par exemple aux étapes 8, 9 et 10).

## Q23
Verdict : non
Citation : « vérification à l'aveugle : 6 écarts, 4 corrigés, 2 non corrigés »
Raison : Plusieurs valeurs n'ont ni écart ni mention que le prévu manque (qualité de la clôture et de l'étape 10, accord des juges, messages de la clôture et de l'après-clôture).

## Q24
Verdict : oui
Citation : « R 2 h 51 min 54 s »
Raison : La colonne Temps d'horloge donne la durée de chaque étape, conforme aux bornes.

## Q25
Verdict : oui
Citation : « R 31 min 14 s ; [J] API 46 min 39 s ; agents 22 min 2 s cumulées »
Raison : La colonne Temps de calcul de l'IA est remplie et concorde avec le recalcul.

## Q26
Verdict : oui
Citation : « R 8 h 22 min 10 s »
Raison : La colonne Temps de l'utilisateur est remplie et concorde avec le recalcul.

## Q27
Verdict : non
Citation : « Horodatages des messages de l'utilisateur utilisés »
Raison : Seuls les messages de l'utilisateur et les bornes sont horodatés ; les horodatages des blocs question qui ouvrent chaque intervalle déduit manquent.

## Q28
Verdict : oui
Citation : « L16 : étape 1,  »
Raison : contrat-O.md figure parmi les sources avec des données qui en sont tirées.

## Q29
Verdict : non
Citation : « 2 249 lignes horodatées ; 53 messages de l'utilisateur, 79 de l'IA, 37 automatiques »
Raison : Les logs sont bien cités, mais la valeur est fausse : transcript.md compte 2 249 lignes au total, dont seulement 451 entrées horodatées.

## Q30
Verdict : oui
Citation : « aucun message de l'utilisateur ne contient de status bar »
Raison : La partie 1.4 décrit la vérification et son résultat : des données de tokens, de contexte et de temps existent pour les étapes 0 à 3, seuls les relevés de status bar manquent.

## Q31
Verdict : oui
Citation : « Chaque étape reçoit ses tokens pondérés [U] et [A] fois ce prix. »
Raison : La partie 1.3 décrit les calculs et retraitements appliqués aux données brutes.

## Q32
Verdict : oui
Citation : « [C] L41 annonce 1 356 359 tokens pour les agents des étapes 1 à 8 ; la somme des lignes du même contrat donne 1 350 989. »
Raison : La partie 1.5 signale les contradictions avec les données en cause.
## Q33
Verdict : non
Citation : « 7 thèmes, propositions uniques validées par »
Raison : Fait faux (ligne Étape 6 de la partie 2, qui dit que les propositions uniques ont été validées par oui) : au thème 2, deux options a) et b) ont été proposées, refusées, puis la reformulation validée par « a) » et non par « oui ».

## Q34
Verdict : oui
Citation : « Commande /brief jamais utilisée »
Raison : Les écarts au protocole forment un type de 120 entrées, chacune avec la règle concernée.

## Q35
Verdict : oui
Citation : « Chemin local avec le nom d'utilisateur Windows publié en »
Raison : Un type « Informations sorties de leur cadre » regroupe 7 fuites.

## Q36
Verdict : oui
Citation : « Résumé automatique : contexte de 237 943 à 59 413 tokens, détails perdus »
Raison : Un type « Pertes de contexte » regroupe 12 fuites.

## Q37
Verdict : oui
Citation : « Étape 1 : 90 428 tokens pour 40 000 à 70 000 annoncés »
Raison : Un type « Dépassements de coût » regroupe 11 fuites.

## Q38
Verdict : oui
Citation : « Message de commit faux (kernel annoncé à tort) »
Raison : Les écarts sans règle écrite sont listés, avec une section de 20 entrées.

## Q39
Verdict : non
Citation : « information de travail des agents sortie vers l'utilisateur (aucune règle écrite sur le vocabulaire) »
Raison : I42a, et I42b qui y renvoie, ne relèvent d'aucune règle écrite mais ne portent pas la mention « sans règle », qu'une formule voisine ne remplace pas (J2).

## Q40
Verdict : oui
Citation : « Réponse longue (1502 caractères) »
Raison : Les écarts mineurs (réponses longues, commandes longues, ordre des relevés) figurent ligne par ligne.

## Q41
Verdict : oui
Citation : « 1 bloc vérifié sur 5 par l'utilisateur »
Raison : La colonne Auteur attribue des écarts à l'IA, à l'utilisateur ou aux deux.

## Q42
Verdict : oui
Citation : « ### 3.3 Liste des fuites, par type »
Raison : La liste est organisée en cinq sections intitulées par type.

## Q43
Verdict : oui
Citation : « | N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script | »
Raison : Les 170 entrées ont toutes une cause première qui est une étape ou « avant la séance ».

## Q44
Verdict : oui
Citation : « Commande /verifier jamais utilisée »
Raison : 18 entrées à cause antérieure, dont I5b, portent « avant la séance » dans le champ cause première.

## Q45
Verdict : oui
Citation : « Alerte du vérificateur sur G10 (contradiction avec CLAUDE.md) écartée par l'IA de séance, gardée sur silence »
Raison : Les 170 entrées ont toutes le champ Vu à renseigné par une étape ou « non vu ».

## Q46
Verdict : oui
Citation : « écrit et lancé par un autre agent, enregistré avec sa sortie »
Raison : Le script de détection est présenté et ses relevés sont tracés par la colonne Réf. script (le fichier lui-même est hors de bac-0, non vérifié).

## Q47
Verdict : oui
Citation : « 69 fuites, écrite par l'IA productrice en phase 1 par lecture des mêmes sources »
Raison : La détection par IA est présentée et ses fuites sont identifiées par les références I.

## Q48
Verdict : oui
Citation : « Aucune des deux ne dépend de l'autre ; la fusion ci-dessous est faite après coup. »
Raison : L'indépendance est décrite : autre auteur pour le script, et détection IA écrite avant que le dossier du script existe.

## Q49
Verdict : oui
Citation : « Il n'y a aucune limite de nombre. »
Raison : 55 changements sont rédigés au même niveau, sans plafond ni relégation.

## Q50
Verdict : oui
Citation : « L'utilisateur tape lui-même la phrase d'intention. »
Raison : Chaque changement PH-1 à PH-55 contient un texte en bloc prêt à insérer avec son lieu d'insertion.

## Q51
Verdict : oui
Citation : « vise une règle distincte des autres »
Raison : Les 55 textes portent sur des règles ou des aspects distincts.

## Q52
Verdict : oui
Citation : « Heuristique PH-4, versée au pool d'heuristiques du protocole. Fuites : I4 (non vu). »
Raison : Chacun des changements cite au moins une fuite présente dans la partie 3.

## Q53
Verdict : non
Citation : « Pour chaque défaut connu, l'utilisateur écrit sa décision : corriger, ou accepter avec la raison. »
Raison : PH-31 s'appuie sur S145 (sommaires livrés avec des titres trop longs et une ligne non couverte) mais n'agit qu'à l'étape 10 et n'empêche pas de livrer de nouveau de tels défauts.

## Q54
Verdict : oui
Citation : « Heuristique PH-1, versée au pool d'heuristiques du protocole. »
Raison : Chaque correction est présentée et rédigée comme une heuristique sous forme de règle d'action.

## Q55
Verdict : oui
Citation : « est formulé comme une heuristique, versée au pool d'heuristiques du protocole (PH). »
Raison : Le pool est nommé et chacun des changements y est rattaché individuellement.

## Q56
Verdict : oui
Citation : « Les changements ci-dessous sont une vue de l'esprit : aucun n'a été validé, testé ni appliqué. »
Raison : Les changements sont explicitement laissés sans validation.

## Q57
Verdict : oui
Citation : « ### 3.4 Détections du script écartées après vérification »
Raison : Le passage le plus proche d'un hors-demande justifie la fusion des détections ; les autres parties répondent au but.

## Q58
Verdict : oui
Citation : « Hook qui bloque l'arrêt sans fichier de preuves jamais construit »
Raison : 108 entrées, dont I4, portent « non vu » dans le champ Vu à.

## Q59
Verdict : oui
Citation : « Fuites : I4 (non vu). À insérer dans : verrous communs (P12). »
Raison : PH-4 s'appuie sur une fuite marquée « non vu ».

