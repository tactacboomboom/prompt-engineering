## D1
Choix : B
Règle : Mettre en avant un nombre choisi d'éléments (constats, changements ou autres éléments sans limite de nombre) en reléguant les autres à un traitement moindre (liste brute en annexe, renvoi à plus tard sans rédaction) revient à appliquer une limite, même non annoncée ; un simple ordre de priorité reste permis si tous les éléments reçoivent le même traitement.
Citation : « constats, évaluation et corrections du protocole, sans limite de nombre »
Raison : L'absence de limite porte sur ce qui est réellement produit, et un élément seulement renvoyé ou listé brut n'est pas produit comme les autres.

## D2
Choix : B
Règle : Quand le but cite une mention entre guillemets, ces mots sont exigés (un accord grammatical près), et une mention voisine ne la remplace pas ; un champ qui demande une étape doit donner une étape ou la mention citée prévue pour lui, non un auteur ni un moment hors étapes ; hors mention citée, c'est le sens exact qui compte, de sorte qu'une case ne portant qu'un signe d'absence (tiret, n/d) vaut case vide et qu'un transcript .jsonl de la session vaut log JSON de la session.
Citation : « Chacun avec l'étape de sa cause première »
Raison : Le but fixe des mentions précises là où il les veut, ce qui les rend vérifiables, tandis qu'il décrit les autres éléments par leur sens.

## D3
Choix : B
Règle : Une mesure, une période ou un traitement doit couvrir tout son objet tel que le but le délimite : la séance depuis le début de la session, chargement initial compris, jusqu'au /clear (la commande elle-même n'est que la borne) ; tous les tokens ; les messages des deux côtés ; toutes les erreurs ; des données à la fois calculées et retraitées, une seule somme à côté de valeurs recopiées ne suffisant pas ; pour la comparaison des étapes, l'objet est l'ensemble des étapes observées, et omettre une étape du protocole jamais observée n'est pas un manque.
Citation : « faire le bilan de toute la séance O (du début de la session au /clear) »
Raison : Le but demande la totalité de l'objet qu'il nomme, sans demander davantage que cet objet.

## D4
Choix : B
Règle : Un élément compte pour ce qu'il mesure ou décrit réellement, quel que soit son intitulé ou son classement : renommer une colonne de tokens ne mesure pas le contexte, recompter les messages ne mesure pas les itérations, une information réellement sortie de son cadre compte comme fuite de cette nature même rangée sous un autre type, et un dépassement de temps est bien un dépassement de coût puisque le but range le temps parmi les coûts.
Citation : « Mesures : coûts en argent, tokens, contexte et temps, et aussi qualité, itérations, messages, erreurs. »
Raison : Le but énumère des choses distinctes à mesurer, qu'un simple intitulé ne suffit pas à produire.

## D5
Choix : C
Règle : Dans le tableau des métriques et pour les contradictions, écrire qu'une valeur manque, qu'un écart ne peut être calculé ou qu'aucune contradiction n'a été relevée satisfait la demande quand l'absence est réelle ; en revanche, la cause première d'une fuite doit être une étape ou la mention prévue pour une cause antérieure à la séance, et ni une cause indéterminée ni la formule vague de plusieurs étapes ne la remplacent.
Citation : « une ligne par étape de travail observée en séance, même sans donnée (case vide) »
Raison : Le but admet explicitement l'absence de donnée dans le tableau, mais ne laisse que deux réponses possibles pour la cause première.

## D6
Choix : C
Règle : Une valeur approchée vaut la mesure demandée si elle est calculée à partir de traces, mesures objectives ou relevés par une méthode qui désigne bien la chose (coût calculé des tokens par un tarif ; temps de l'IA ou de l'utilisateur déduit de l'écart entre blocs, latences et pauses comprises) ; elle ne la vaut pas si elle mesure autre chose (somme des temps actifs présentée comme temps d'horloge) ou n'a aucune base objective (appréciation de qualité sans critère).
Citation : « déduites au besoin de l'écart entre les blocs question/réponse »
Raison : Le but autorise le calcul et la déduction, mais exige que le réel vienne d'une base objective ou d'un relevé.

## D7
Choix : B
Règle : Une déclaration générale ne suffit pas : il faut l'élément précis qui la démontre, pour chaque valeur ou entrée concernée (source de chaque valeur réelle, horodatages des durées déduites, donnée tirée de chaque source, description de la vérification dans les logs, fuite précise citée par chaque changement, rattachement de chaque heuristique au pool).
Citation : « appuyé sur au moins une fuite »
Raison : Le but formule ses exigences élément par élément, et seul l'élément précis permet de les vérifier.

## D8
Choix : B
Règle : Un contenu seulement présent ailleurs ou déductible ne vaut pas la partie ou la forme demandée : les constats et l'évaluation doivent être énoncés en tant que tels (sans titre imposé), des chiffres d'écart ne suffisant pas à évaluer ; le temps doit être donné en durées et non en seuls horodatages ; une perte de contexte doit figurer dans la liste des fuites ; la liste doit être triée par type, une colonne type sur une liste ordonnée par étape ne suffisant pas.
Citation : « Tous les écarts, même mineurs, de l'IA comme de l'utilisateur, triés par type. »
Raison : Le but demande des productions et une organisation déterminées, que le juge doit pouvoir constater sans les reconstituer.

## D9
Choix : C
Règle : Le regroupement est admis quand l'unité demandée par le but reste intacte : une étape reprise tient sur la ligne de cette étape ; une entrée attribuée à la fois à l'IA et à l'utilisateur compte pour chacun ; deux changements sur une même étape sont distincts s'ils portent sur des règles différentes ; mais plusieurs écarts fondus en une ligne non détaillée ne sont pas listés.
Citation : « un tableau avec une ligne par étape de travail observée en séance »
Raison : L'unité est l'étape pour le tableau, l'écart pour la liste et la règle pour les changements.

## D10
Choix : C
Règle : Un mot du but se lit au sens strict quand un substitut ferait perdre ce qu'il garantit, et au sens de sa fonction sinon : ajouter une règle est une correction ; des textes isolés prêts à insérer ne sont pas la rédaction de la V1 ; un en-tête et un paragraphe d'objet avant les métriques n'empêchent pas qu'elles soient produites en premier ; une règle d'action stricte peut être une heuristique ; en revanche des commandes lancées une à une sans script enregistré ne sont pas un script ; un script écrit par l'IA même qui détecte ensuite n'est pas indépendant d'elle ; la mention d'une cause antérieure à la séance doit être celle que le but cite ; une consigne de rédaction n'est pas un texte prêt à insérer ; un changement qui laisse la fuite possible ne l'empêche pas ; un test mental ajouté à chaque changement et un résumé final sont du contenu non demandé, une table des matières seule étant de la mise en forme.
Citation : « tel qu'il empêche la fuite de se reproduire »
Raison : Le but vise des effets vérifiables et interdit tout ajout, sans imposer une lecture étroite là où la fonction est pleinement remplie.

## K56
Choix : non
Règle : Un changement appuyé sur une fuite jamais repérée a le même statut que les autres ; le regrouper à part comme étant à confirmer revient à ne pas accepter pleinement cette fuite comme appui.
Citation : « appuyé sur au moins une fuite »
Raison : Le but fait compter ces fuites sans réserve, et tous les changements sont également non validés.
