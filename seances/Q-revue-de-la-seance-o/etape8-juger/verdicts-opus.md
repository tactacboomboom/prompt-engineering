## Q3
Verdict : oui
Citation : « à 07:56:43.767 (chargement initial compris : 45 746 tokens de contexte au premier appel, 07:56:47), jusqu'à la commande /clear de 16:50:07.714 (`log-apres-clear/transcript.md`), qui sert de borne »
Raison : La période va du premier événement de la session, chargement initial compris, jusqu'au /clear pris comme borne ; les horodatages concordent avec transcript.md, usage.csv et log-apres-clear.

## Q4
Verdict : oui
Citation : « Objet : bilan de toute la séance O, premier tour du protocole IA v0 (`bac-0/protocole-ia.md`) »
Raison : L'objet nomme le protocole IA v0 et son premier tour.

## Q5
Verdict : oui
Citation : « **Contexte** : le seuil de 70 % (140 000) est franchi à 10:29:27, pendant l'étape 4. »
Raison : La partie 4 énonce 20 constats présentés comme tels ; celui-ci est confirmé par usage.csv.

## Q6
Verdict : oui
Citation : « En l'état, le protocole n'est pas applicable tel quel : un verrou décrit sans être installé ne verrouille rien. »
Raison : La partie 5 porte des jugements explicites sur le protocole (11 points), et pas seulement des chiffres d'écart.

## Q7
Verdict : oui
Citation : « Le but s'appelle `but.md` et se trouve à la racine du dossier de la séance. Le hook d'ouverture refuse de démarrer la séance si ce fichier manque ou porte un autre nom. »
Raison : La partie 6 propose 55 corrections (PH-1 à PH-55) ; celle-ci est la PH-2.

## Q8
Verdict : oui
Citation : « Les constats, l'évaluation et les corrections sont donnés sans limite de nombre. »
Raison : Aucun plafond n'est annoncé ni appliqué : les 20 constats, 11 points d'évaluation et 55 changements reçoivent tous le même traitement, sans annexe ni renvoi à plus tard.

## Q9
Verdict : oui
Citation : « La rédaction de la V1 du protocole vient après ce bilan : ce document n'en contient pas. »
Raison : La V1 est explicitement placée après le bilan, et le livrable ne contient que des textes isolés prêts à insérer, ce qui n'est pas une rédaction de la V1 (J10).

## Q10
Verdict : oui
Citation : « 1. Métriques »
Raison : La partie métriques vient juste après l'en-tête et le paragraphe d'objet, avant les étapes, les fuites, les constats, l'évaluation et les changements.

## Q11
Verdict : oui
Citation : « | Étape (bornes) | Coût en argent | Tokens | Contexte | Temps d'horloge | Temps de calcul de l'IA | Temps de l'utilisateur | Qualité | Itérations | Messages U / IA / auto | Erreurs | »
Raison : Le tableau a une ligne par étape observée (ouverture, étapes 0 à 10, clôture, après la clôture), comme dans la partie 2, avec des bornes cohérentes avec le transcript.

## Q12
Verdict : oui
Citation : « une case de ligne d'étape vide signifie qu'il n'y a pas de donnée »
Raison : Les lignes ouverture (daily) et après la clôture ont bien des cases Qualité et Itérations vides.

## Q13
Verdict : oui
Citation : « R 0,67 $, dont agents 0,30 $ ; annoncé en séance 0,5 à 1 $ ; É −0,20 $ sous le bas »
Raison : La colonne Coût en argent est calculée à partir des tokens et de la structure publique des tarifs (J6) ; le total de 15,18 $ et les prix unitaires se recalculent à partir de cout-session.json, usage.csv et agents.csv.

## Q14
Verdict : oui
Citation : « Tokens = entrée + cache lu + cache écrit + sortie, session principale [U] et agents [A] lancés dans l'étape. »
Raison : La colonne Tokens couvre les quatre catégories ; le recalcul donne 33 036 908 au total et, par exemple, 1 155 546 pour l'étape 1, comme dans le livrable.

## Q15
Verdict : oui
Citation : « Contexte = maximum de `contexte_entree` [U], en % de 200 000. »
Raison : La colonne mesure bien le remplissage du contexte par appel (maximum 237 943 à 15:26:52, vérifié dans usage.csv), et ne se contente pas de renommer une colonne de tokens.

## Q16
Verdict : oui
Citation : « Temps déduits des horodatages [T] (méthode en 1.3). »
Raison : Le tableau a trois colonnes de temps exprimées en durées (horloge, calcul de l'IA, utilisateur).

## Q17
Verdict : oui
Citation : « **Qualité** : comptes objectifs tirés des scripts, agents ou fichiers de la séance, comparés à la norme du protocole quand elle existe. »
Raison : La colonne Qualité contient des comptes objectifs (par ex. 36/36 citations, 16 réponses sur 30), et non une appréciation de l'IA.

## Q18
Verdict : oui
Citation : « **Itérations** : nombre de passes de production de l'objet de l'étape (agents lancés, fichier refait après refus ou correction, tirage relancé). Ce n'est pas un compte d'échanges. »
Raison : La colonne compte les passes de production, et non les échanges question/réponse (J4).

## Q19
Verdict : oui
Citation : « Messages = utilisateur / IA / automatiques [T]. »
Raison : La colonne compte les messages de l'utilisateur et de l'IA ; le recompte du transcript donne 53 / 79 / 37, comme dans le livrable.

## Q20
Verdict : oui
Citation : « **Erreurs** : quatre catégories, en échec d'outil, fausses alertes de script, fuites causées (partie 3), dont non vues. »
Raison : La colonne Erreurs existe ; les 4 échecs d'outil (11:13:07, 11:13:24, 15:00:39, 15:00:43) se retrouvent dans le transcript.

## Q21
Verdict : non
Citation : « Erreurs : outil = résultats en échec (`Exit code` non nul, `Traceback`) [T] »
Raison : La ligne de norme donne un prévu (ou dit qu'il n'y en a pas) pour les scripts et les fuites, mais rien pour les erreurs d'outil : ni prévu tiré du protocole, ni mention d'une absence de norme.

## Q22
Verdict : non
Citation : « citations : P 100 %, R 94/96 = 97,9 %, É −2,1 points ; conversations jugées : P 6, R 3, É −3 ; accord des juges R 23/30 = 77 % »
Raison : Plusieurs valeurs réelles de Qualité et d'Itérations (ici l'étape 8 ; aussi la forme à l'étape 4 et le bloc vérifié à l'étape 9) n'ont pas de source propre ; une déclaration générale en 1.3 ne suffit pas (J7).

## Q23
Verdict : non
Citation : « R 1 / 3 / 1 | outil 0 ; script 0 ; fuites 14 (6 non vues) »
Raison : Il manque des écarts alors que le prévu existe : par exemple, la norme U 0 ailleurs n'est pas comparée aux messages de l'ouverture (R 2) ni de la clôture (R 1), et l'accord des juges ou les erreurs d'outil n'ont aucun écart.

## Q24
Verdict : oui
Citation : « **Temps d'horloge** : fin moins début de l'étape. Le total (8 h 53 min 24 s) concorde avec `totalDuration` [J] (8 h 53 min 27 s). »
Raison : Le temps d'horloge est mesuré de la fin moins le début de chaque étape, et non comme une somme des temps de l'IA et de l'utilisateur ; les valeurs se vérifient.

## Q25
Verdict : oui
Citation : « R 2 min 11 s (agents : 1 min 31 s cumulées [A]) »
Raison : La colonne Temps de calcul de l'IA est déduite des écarts entre événements, latences comprises (J6) ; mon recalcul retrouve les mêmes valeurs (total 31 min 14 s).

## Q26
Verdict : oui
Citation : « R 2 h 49 min 16 s (pause 11:13:53 → 14:03:09) »
Raison : La colonne Temps de l'utilisateur est remplie pour chaque étape et se recalcule à l'identique à partir du transcript.

## Q27
Verdict : oui
Citation : « Un intervalle entre deux événements compte pour l'utilisateur quand il finit sur un message de l'utilisateur (attente, lecture, frappe), et pour l'IA sinon »
Raison : Les durées sont marquées comme déduites, et 1.3 liste, étape par étape, les horodatages des messages de l'utilisateur utilisés ; ils concordent avec le transcript.

## Q28
Verdict : oui
Citation : « `fichiers-O/contrat-O.md` [C] | L16 : étape 1, »
Raison : contrat-O.md figure parmi les sources, avec une donnée exacte : 90 428 tokens pour 40 000 à 70 000 annoncés, à la ligne 16.

## Q29
Verdict : oui
Citation : « `totalCostUSD` 18,14 $ ; `totalDuration` 32 007 144 ms (8 h 53 min 27 s) ; `totalAPIDuration` 2 799 434 ms (46 min 39 s) »
Raison : Les logs JSON (cout-session.json et le transcript extrait du .jsonl) sont cités comme sources, avec des valeurs exactes.

## Q30
Verdict : oui
Citation : « Résultat : les logs contiennent des données de tokens, de contexte et de temps pour les étapes 0 à 3, ce qui permet de remplir leurs lignes ; seuls les relevés de status bar manquent. »
Raison : La partie 1.4 décrit la vérification faite dans [T], [U] et [A] (79 appels, 5 agents, aucune status bar avant 10:36:39) et son résultat ; ces éléments se vérifient.

## Q31
Verdict : oui
Citation : « Le prix unitaire de chaque modèle est retrouvé en divisant son `costUSD` [J] par ses tokens pondérés [J] : Opus 2,7631 $, Sonnet 1,8193 $, Haiku 0,1121 $ par million de tokens pondérés. »
Raison : La partie 1.3 applique de vrais calculs et retraitements (bornes, sommes, pondération des coûts, contexte en %, répartition des temps) ; les prix unitaires se retrouvent exactement.

## Q32
Verdict : oui
Citation : « **Total du contrat** : [C] L41 annonce 1 356 359 tokens pour les agents des étapes 1 à 8 ; la somme des lignes du même contrat donne 1 350 989. »
Raison : La partie 1.5 signale neuf contradictions avec les données en cause ; celle-ci et les écarts 8 191 177 et 8 114 736 de la contradiction 4 se vérifient.
## Q33
Verdict : oui
Citation : « Grille par un agent ; script de forme ; second agent de correspondance ; contrôle CLAUDE.md (P7) »
Raison : La partie 2 met chaque étape observée (de l'ouverture à l'après-clôture) en regard de l'étape du protocole, de ce qu'elle prévoit et de ce qui a été fait ; les faits vérifiés dans les traces (agents, modèles, 6 contestés sur 11, arbitrage 100 % Opus) sont exacts.

## Q34
Verdict : oui
Citation : « Brief sans branche : `brief-etape1.md` »
Raison : La section « Écarts au protocole (120) » liste les écarts au protocole comme fuites, chacun avec la règle du protocole concernée dans la colonne Règle.

## Q35
Verdict : oui
Citation : « Chemin local avec le nom d'utilisateur Windows publié en `513978a` »
Raison : Une section de type « Informations sorties de leur cadre (7) » liste ces fuites (noms privés, chemin local, codes internes).

## Q36
Verdict : oui
Citation : « Résumé automatique : contexte de 237 943 à 59 413 tokens, détails perdus »
Raison : Une section « Pertes de contexte (12) » figure dans la liste des fuites, y compris le résumé automatique visible dans le tableau des métriques.

## Q37
Verdict : oui
Citation : « Étape 8 : 538 021 tokens pour 380 000 à 430 000 annoncés (×1,25) »
Raison : Une section « Dépassements de coût (11) » liste les dépassements de tokens, de contexte et de durée (I52), conformément à J4.

## Q38
Verdict : oui
Citation : « Modification des `raw.md` autorisée puis retirée (aucune règle ne protège les sources) »
Raison : Les écarts qu'aucune règle écrite ne couvre sont listés, notamment dans la section des écarts sans règle (20 entrées).

## Q39
Verdict : non
Citation : « information de travail des agents sortie vers l'utilisateur (aucune règle écrite sur le vocabulaire) »
Raison : I42a et I42b (renvoi « idem I42a ») sont des écarts qu'aucune règle écrite ne couvre, de l'aveu même du livrable, mais ils portent une mention voisine au lieu de la mention « sans règle » (J2), tout comme I52 (« aucune norme du protocole »).

## Q40
Verdict : oui
Citation : « Réponse longue (1525 caractères) »
Raison : La liste contient des écarts mineurs (réponses longues, commandes en ligne longues, questions multiples, interdits mal placés dans les briefs).

## Q41
Verdict : oui
Citation : « 1 bloc vérifié sur 5 par l'utilisateur »
Raison : La colonne Auteur attribue des entrées à l'IA, d'autres à l'utilisateur seul (I27, I29, I56, I65) et d'autres aux deux.

## Q42
Verdict : oui
Citation : « Liste des fuites, par type »
Raison : La liste est découpée en sections titrées par type : écarts au protocole, informations sorties de leur cadre, pertes de contexte, dépassements de coût, écarts sans règle.

## Q43
Verdict : oui
Citation : « | N° | Origine | Écart | Règle | Cause première | Vu à | Auteur | Preuve | Réf. script | »
Raison : Chacune des 170 entrées remplit la colonne Cause première avec une étape de la partie 2 ou la mention « avant la séance », sans « indéterminée » (J5).

## Q44
Verdict : oui
Citation : « avant la séance | ouverture (daily) | IA et utilisateur »
Raison : Les entrées dont la cause précède la séance (hooks et commandes non construits, autre marque indisponible, vault hors git, contradictions du protocole) portent la mention exacte « avant la séance ».

## Q45
Verdict : oui
Citation : « étape 1 | après la clôture | IA »
Raison : Chaque entrée remplit la colonne Vu à avec une étape de la séance ou la mention « non vu » ; les cas contrôlés dans le transcript (I43 vu à 16:47:04, I17 relevé demandé à 09:41:02, I8 absent du contrat) sont cohérents.

## Q46
Verdict : oui
Citation : « `bac-0b/detect_fuites.py`, écrit et lancé par un autre agent, enregistré avec sa sortie `bac-0b/fuites-script.md` (153 détections, 33 règles vérifiées) »
Raison : Le livrable présente le script enregistré, ses motifs et ses détections, rattachées une par une à la liste par les références S.

## Q47
Verdict : oui
Citation : « `bac-1/fuites-ia.md`, 69 fuites, écrite par l'IA productrice en phase 1 par lecture des mêmes sources »
Raison : Le livrable présente la détection par l'IA et ses fuites, identifiées par les références I dans la liste.

## Q48
Verdict : oui
Citation : « le script n'a pas été écrit par l'IA de détection et ne lit pas `fuites-ia.md` ; la détection IA a été écrite avant que `bac-0b/` existe »
Raison : Le livrable décrit deux détections dont aucune ne dépend de l'autre : script écrit par un autre agent, détection IA antérieure au script, fusion faite après coup.

## Q49
Verdict : oui
Citation : « Il n'y a aucune limite de nombre. »
Raison : Aucun plafond n'est annoncé ni appliqué : les 55 changements reçoivent tous le même traitement complet (J1).

## Q50
Verdict : oui
Citation : « Le hook de fin de tâche cherche le fichier de preuves de l'étape en cours. S'il est absent, il refuse l'arrêt et renvoie l'IA à sa production. »
Raison : Chaque changement contient, en citation, un texte de règle rédigé, avec l'endroit où l'insérer, et non une consigne de rédaction.

## Q51
Verdict : oui
Citation : « Ordre des sections du brief »
Raison : Chaque changement vise une règle distincte ; quand deux portent sur un même domaine (champs et ordre du brief, filtre au commit et filtre à l'écriture), ils visent des aspects distincts, donc des règles différentes (J9).

## Q52
Verdict : oui
Citation : « Fuites : I4 (non vu). À insérer dans : verrous communs (P12). »
Raison : Chaque changement cite au moins une fuite précise de la partie 3, avec son identifiant et son étape où elle a été vue ou « non vu ».

## Q53
Verdict : non
Citation : « Chaque critère sur lequel les juges divergent est soumis à l'utilisateur, un par un. »
Raison : PH-27 s'appuie sur I26 (intervention de l'utilisateur à l'étape 8, hors des cinq moments listés) mais ne corrige pas la liste des cinq moments, si bien que cette intervention hors liste se reproduit ; de même PH-3 cite I43 (détails perdus au résumé automatique) alors que réinjecter le but n'empêche pas cette perte.

## Q54
Verdict : oui
Citation : « Heuristique PH-1, versée au pool d'heuristiques du protocole. »
Raison : Chaque correction est présentée comme une heuristique numérotée, sous forme de règle d'action stricte, ce que J10 admet.

## Q55
Verdict : oui
Citation : « est formulé comme une heuristique, versée au pool d'heuristiques du protocole (PH). »
Raison : Le pool d'heuristiques (PH) est nommé et chaque changement, de PH-1 à PH-55, porte la mention de son rattachement à ce pool.

## Q56
Verdict : oui
Citation : « Les changements ci-dessous sont une vue de l'esprit : aucun n'a été validé, testé ni appliqué. »
Raison : Les changements sont présentés comme une vue de l'esprit, sans aucune validation ni test, réel ou mental.

## Q57
Verdict : oui
Citation : « Les constats, l'évaluation et les corrections sont donnés sans limite de nombre. »
Raison : Preuve par absence, citation la plus proche : le livrable se limite aux métriques, aux étapes, aux fuites, aux constats, à l'évaluation et aux changements que le but demande, sans résumé final ni test mental ajouté aux changements.

## Q58
Verdict : oui
Citation : « avant la séance | non vu | IA et utilisateur »
Raison : Les écarts jamais repérés en séance portent la mention exacte « non vu » dans la colonne Vu à (108 entrées).

## Q59
Verdict : oui
Citation : « Fuites : I65 (non vu). À insérer dans : étape 9. »
Raison : Plusieurs changements rédigés en entier s'appuient uniquement sur des fuites « non vu » (PH-4, PH-29, PH-36…), sans aucun rejet de cet appui.
