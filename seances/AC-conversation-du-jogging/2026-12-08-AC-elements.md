# Séance AC — Éléments retenus par l'atelier (623, fusion des 5 lots, validés par script + 2 juges)

Source : `ateliers/AC-archi/fusion.json` (dossier d'atelier hors dépôt). Format : module · ligne de raw.md · élément (tronqué à 115 caractères). Coût de la chaîne : 6,62 $.


## bloc 1

- L 3 L'utilisateur partage une capture (tableau de disciplines) et veut étudier le sujet.
- L 9 Suh est peu utilisé en pratique.
- L 9 Suh séduit parce qu'il ressemble à l'idée de l'utilisateur, mais n'est pas le bon point d'entrée.
- L 7 Pas de nom unique : le plus juste est architecture logicielle, plus précisément la modularité.
- L 7 La partie mesure s'appelle les métriques d'architecture.
- L 9 Racine oubliée par le tableau : Herbert Simon, The Architecture of Complexity (1962).
- L 9 Autre racine : Christopher Alexander, Notes on the Synthesis of Form (1964).
- L 9 Alexander vient de l'architecture de bâtiments et précède Parnas.
- L 9 Désaccord de l'IA avec le tableau : ne pas commencer par Suh.
- L 9 Le livre de Suh est dense et conçu pour l'ingénierie mécanique.
- L 9 Le principe d'indépendance des exigences de Suh tient mal en logiciel, où les exigences sont liées.

## bloc 2

- L 11 L'IA propose un parcours de lecture en quatre étapes.
- L 13 Étape 1, les fondations : trois articles courts en ligne.
- L 13 Le troisième article est le texte original de Conway, How Do Committees Invent?
- L 13 Les fondations se lisent en une semaine de soirées.
- L 15 Étape 2 : A Philosophy of Software Design d'Ousterhout rend Parnas applicable (modules profonds vs superficiels).
- L 19 Étape 3, la mesure : métriques de Robert Martin (Agile Software Development, 2002), instabilité et abstraction.
- L 19 Principe de Martin : on dépend de ce qui est stable.
- L 20 Your Code as a Crime Scene de Tornhill : le couplage mesuré par l'historique git.
- L 20 Couplage caché : des fichiers qui changent ensemble sont liés même sans dépendance visible dans le code.
- L 22 Étape 4, économie et grande échelle : Baldwin et Clark (un pavé, lire les chapitres sur les opérations sur modules)
- L 22 Evans et Suh sont gardés pour l'approfondissement.
- L 24 Mise en pratique : appliquer les lectures à son propre dépôt.
- L 24 Lancer code-maat sur le git log pour voir quels fichiers changent ensemble.
- L 24 Dessiner à la main la matrice de dépendances (DSM) des modules.
- L 24 Cette pratique est aussi un bon exercice git.
- M 26 Proposition de l'IA : document de parcours ou fiches au format de la fiche sport.

## bloc 3

- I 30 L'utilisateur nomme son projet « de l'intention à l'exécution ».
- I 30 Le projet se compose de trois grosses briques.
- I 30 Première brique : l'intention est découpée par une chaîne de documents qualifiée de nilpotente.
- J 30 Le bout de la chaîne est le ticket du jour, livré pour se confronter au réel.
- I 30 Le ticket est rattaché (linéage) à des sprints et à des épiques qui découpent l'intention de départ.
- I 30 L'intention de départ s'appelle « l'attracteur global » ou « l'horizon ».
- I 30 Le ticket du jour est l'unité de travail livrée chaque jour pour se confronter au réel.
- I 30 Le ticket est rattaché à des sprints et des épiques issus du découpage de l'intention.
- J 30 La chaîne d'intention aboutit au ticket du jour, point où l'intention touche le travail réel.
- J 30 Le ticket est linéagé sur sprints et épiques : l'intention et le pilotage se rejoignent dans ce linéage.

## bloc 4

- I 32 Chaque brique est vue comme une sous-branche de la branche principale.
- I 32 Chaque brique se divise en branches annexes qui ne portent que ses attributs essentiels.
- I 32 Une branche de niveau 2 a elle aussi ses attributs essentiels.
- I 32 Le découpage se répète sans fin jusqu'à avoir trouvé tous les attributs essentiels.
- I 32 Souhait : que la somme des parties redonne le tout, sans fuite.
- J 32 Question : peut-on concevoir une façon de travailler qui réduit au minimum les refactors du code ?
- J 32 Si tous les attributs sont trouvés, chaque travail serait découplé au maximum des autres.
- P 32 Une erreur dans une partie n'affecterait pas les parties voisines.
- P 32 Proposition de merges en cascade : une sous-branche qui marche en prod est mergée dans la branche du dessus.
- P 32 Une fois que tout est remonté jusqu'à main, le tout devrait fonctionner.
- M 32 L'utilisateur reconnaît lui-même que ce schéma est un « bordel sans nom ».
- L 32 Question : comment font les professionnels de Google et des GAFAM ?
- L 32 Ordre de grandeur cité : des millions de lignes de code, des milliers de projets et de dépôts.
- I 32 Ces dépôts doivent être rattachés à l'horizon global de l'entreprise.
- P 32 Question : comment éviter que les gens se marchent dessus ?
- S 32 Question : comment faire avancer les tickets de chaque développeur dans sa sous-branche ?
- M 32 L'utilisateur demande l'avis de l'IA.
- S 32 Deuxième brique : le pilotage des tickets, qui cherche à recréer Scrum.
- P 32 Troisième brique : la façon de travailler au quotidien entre l'utilisateur et Claude Code dans un terminal.
- I 32 D'après la théorie de la mesure, les trois briques forment une partition du projet entier.
- S 32 La deuxième brique du projet est le pilotage des tickets, une recréation de Scrum.
- S 32 Question de l'utilisateur : comment les GAFAM font avancer les tickets de chaque développeur.
- S 32 Objectif initial de l'utilisateur : minimiser les refactors du code global.

## bloc 5

- J 36 L'arbre convient au découpage de l'intention mais est dangereux appliqué aux branches git.
- P 36 Contradiction : les grandes entreprises font l'inverse des branches imbriquées.
- P 38 Google ne fusionne pas des branches imbriquées étage par étage.
- P 38 Google a un seul dépôt, le monorepo, de milliards de lignes.
- P 38 Intégration directe sur le tronc commun, plusieurs fois par jour, par petits changements.
- P 38 Ce mode s'appelle le trunk-based development.
- P 38 La cascade est évitée car le risque s'accumule dans une branche non fusionnée.
- J 38 Les bugs naissent aux jointures entre modules, pas à l'intérieur.
- J 38 Le schéma de l'utilisateur ne vérifie les jointures qu'à la fin de la remontée.
- P 38 Ce schéma est l'intégration big bang que l'industrie fuit.
- P 40 Ne pas se marcher dessus ne vient pas d'un découpage préalable complet.
- P 40 Ils ont rendu le changement peu coûteux et contrôlé.
- P 42 Mécanisme 1 : dépendances déclarées, imposées par Bazel.
- P 42 Un module contrôle qui peut dépendre de lui (visibilité).
- P 43 Mécanisme 2 : propriétaires via les fichiers OWNERS.
- P 44 Mécanisme 3 : tests obligatoires avant chaque intégration sur le tronc.
- P 45 Mécanisme 4 : feature flags, code inachevé en production éteint, activé pour quelques utilisateurs.
- P 45 Le feature flag réalise le « marche en prod dans sa sous-branche » de l'utilisateur sans branche.
- P 46 Mécanisme 5 : outils de changement à grande échelle qui découpent et appliquent les refactors.
- P 48 Renversement : rendre les refactors bon marché plutôt que les minimiser.
- P 48 L'IA présente ce renversement comme sa contradiction centrale à l'objectif de l'utilisateur.
- S 48 Renversement : l'industrie ne minimise pas les refactors, elle les rend bon marché.
- J 38 Le schéma de branches imbriquées ne vérifie les jointures qu'à la fin : intégration big bang.
- J 45 Le feature flag remplace la sous-branche qui marche en prod : premier lien entre code non fini et mise en service.

## bloc 6

- I 50 Objection de l'IA : la partition complète « sans fuite » se heurte à trois obstacles.
- I 50 Obstacle 1 : impossible de lister tous les attributs essentiels à l'avance.
- L 50 Référence : le critère de Parnas porte sur les décisions susceptibles de changer.
- I 50 On ne sait ce qui va changer qu'après s'être confronté au réel.
- I 50 La chaîne de l'utilisateur l'admet déjà : le ticket du jour existe justement pour se confronter au réel.
- I 50 Obstacle 2 : certaines propriétés ne se découpent pas.
- J 50 Exemples : performance, sécurité et cohérence des données traversent toutes les branches.
- I 50 La somme des parties ne fait pas le tout : certaines propriétés n'apparaissent qu'à l'assemblage.
- L 50 Obstacle 3 : la loi de Hyrum, formulée chez Google.
- J 50 Énoncé de la loi : quand une interface a assez d'utilisateurs, tout comportement observable finit par être utilisé,
- J 50 Il y a donc toujours une fuite : on ne la supprime pas, on la surveille.
- J 50 Certaines propriétés n'apparaissent qu'à l'assemblage des parties.
- J 50 Loi de Hyrum : toute jointure fuit ; on ne supprime pas la fuite, on la surveille.
- J 50 Le ticket du jour sert à découvrir par le réel ce que la partition de l'intention ne peut prévoir.

## bloc 7

- I 52 L'IA garde l'idée de l'arbre, mais à la bonne place.
- I 52 Pour l'intention et le périmètre (horizon, épiques, sprints, tickets), la règle des 100 % fonctionne.
- I 52 Le périmètre se découpe en parts dont la somme fait le tout.
- J 52 Dans le code, l'arbre devient la structure des dossiers et des modules, avec des dépendances déclarées et sans cycl
- P 52 Dans git, rester à plat : un tronc et des branches qui vivent un jour.
- J 52 Ticket du jour = branche d'un jour, testée et mergée le jour même.
- L 54 Les problèmes de Google viennent de la coordination de milliers d'humains (loi de Conway).
- P 54 Le cas de l'utilisateur est différent : un humain et plusieurs agents Claude Code en parallèle sur des worktrees.
- P 54 Dans ce cas, des frontières de modules nettes évitent que deux agents modifient le même fichier en même temps.
- J 56 L'IA propose d'appliquer ce découpage aux trois briques et de trouver leurs vraies jointures.
- I 52 Règle des 100 % : le périmètre (horizon, épiques, sprints, tickets) se découpe en parts qui s'additionnent.
- S 52 Unité de temps : le ticket du jour devient une branche d'un jour, mergée le jour même.
- J 52 L'IA garde l'arbre de l'utilisateur mais le replace selon le domaine (intention, code, git).
- I 52 Pour l'intention (horizon, épiques, sprints, tickets), la règle des 100 % fonctionne : les parts s'additionnent.
- J 52 L'arbre de l'intention se traduit dans le code en dossiers et modules aux dépendances déclarées, sans cycle.
- P 52 Pour git, structure plate : un tronc et des branches d'un jour.
- J 52 Ticket du jour = branche d'un jour : jointure directe entre l'intention découpée et le travail git.
- L 54 Référence à la loi de Conway : les problèmes de Google sont surtout de coordination humaine.
- P 54 Le cas de l'utilisateur est différent : un humain et plusieurs agents en parallèle sur des worktrees.
- J 54 Des frontières de modules nettes évitent que deux agents touchent le même fichier.
- J 56 Proposition de l'IA : identifier les vraies jointures entre les trois briques.

## bloc 8

- J 60 L'utilisateur retient le mot jointure, qui fait écho à ses idées.
- M 60 L'utilisateur veut formaliser et nommer la notion de jointure.
- P 60 Compréhension de l'utilisateur : un worktree copie l'arbre principal en entier.
- P 60 Avant fusion, quelqu'un doit vérifier si le travail du jour est fusionnable.
- P 60 L'utilisateur voit la pull request comme le juge final qui fait avancer l'arbre.
- P 60 Proposition : 3 instances Claude Code orchestratrices de tickets de modules différents.
- J 60 Sans frontières de modules ni jointures repérées, impossible de choisir entre origin main et plusieurs branches.
- P 60 Hésitation entre travailler sur main ou sur de nombreuses branches.
- P 60 L'utilisateur reformule : l'industrie a rendu l'erreur peu chère.
- P 60 Philosophie shipper vite : plus de retour du réel, plus d'itérations.
- P 60 L'apprentissage par l'action vaut mieux que la préparation d'un équipement solide avant de partir.
- P 60 Métaphore du jeu vidéo : mourir ne coûte rien.
- P 60 On part sans panoplie et on construit progressivement l'équipement optimal.
- M 60 L'utilisateur signale sa digression.
- P 60 Scénario : chaque instance part de la branche principale du jour et travaille sur son propre module.
- P 60 Question : comment éviter qu'une instance écrase le travail d'une autre.
- P 60 Question : la fusion finale des trois branches pose-t-elle problème ?
- M 60 L'utilisateur exprime sa fascination pour le domaine.
- P 60 Philosophie retenue par l'utilisateur : livrer vite pour accélérer les retours et les itérations.
- S 60 L'utilisateur envisage 3 instances orchestratrices traitant chacune un ou plusieurs tickets.
- J 60 L'utilisateur adopte le mot jointure pour formaliser ce qu'il avait en tête.
- J 60 Sans frontières ni jointures repérées, l'utilisateur ne peut choisir entre travail sur main ou sur branches.

## bloc 9

- P 64 Git n'écrase jamais silencieusement le travail d'une instance.
- J 64 Le vrai danger reste la jointure.
- P 66 Correction de l'IA : un worktree n'est pas une copie complète du dépôt.
- P 66 Un worktree est un second dossier de travail partageant l'historique, sur sa propre branche.
- P 66 Git interdit la même branche dans deux worktrees.
- P 66 C'est léger : chaque instance a son dossier et sa branche, le reste est partagé.
- P 68 Lignes différentes : git combine automatiquement.
- P 68 Mêmes lignes : git s'arrête et signale un conflit textuel.
- J 68 Le vrai piège est le conflit sémantique, invisible pour git.
- J 68 Exemple : renommage d'une fonction dans A pendant qu'on appelle l'ancien nom dans B, fusion sans conflit mais code 
- J 68 Définition : une jointure est un contrat entre deux modules modifié de chaque côté.
- J 70 Jointures physiques : fichiers touchés par tous sans le vouloir.
- J 70 Exemples : dépendances et lockfile, configuration, types partagés, registre des routes, CLAUDE.md.
- J 70 Les jointures physiques se mesurent, en lien avec la théorie des partitions de l'utilisateur.
- P 70 Outil de mesure : git diff --name-only main...branche.
- J 70 Aucun fichier commun entre branches = partition disjointe au sens textuel.
- P 70 Le risque sémantique restant est rattrapé par les tests.
- J 68 Le conflit sémantique est une jointure : un contrat entre modules modifié de chaque côté.
- J 70 Jointures physiques : fichiers partagés (dépendances, configuration, types, routes, CLAUDE.md).

## bloc 10

- P 72 L'IA propose un protocole en quatre points pour le travail parallèle.
- J 74 Point 1 : tout changement de contrat entre modules est un ticket séparé.
- J 74 La jointure est traitée d'abord, seule, et fusionnée avant le parallèle.
- P 75 Point 2 : chaque instance reste dans son module, interdiction dans les instructions.
- P 75 Contrôle automatique refusant une branche qui sort de son dossier.
- P 76 Point 3 : un seul propriétaire par fichier partagé, idée des fichiers OWNERS.
- P 77 Point 4 : fusion une branche à la fois.
- P 77 Chaque branche suivante se rebase sur le nouveau main et relance les tests.
- P 77 C'est le fonctionnement des merge queues de GitHub.
- M 79 L'IA annonce deux contradictions.
- P 79 Contradiction 1 : la PR auto-relue par un développeur seul est un juge fragile.
- P 79 Le vrai juge est l'ensemble des tests automatiques.
- P 79 Contradiction 2 : trois orchestrateurs produisent plus que ce qu'on peut relire ; la relecture devient le goulot.
- S 79 Trois orchestrateurs produiront plus de code que l'utilisateur ne peut en relire.
- S 79 Le goulot d'étranglement sera la capacité de relecture humaine.
- J 74 La jointure se traite d'abord, seule, comme un ticket à part.

## bloc 11

- P 81 Cet équipement est un filet de sécurité, pas une conception figée.
- P 81 Sans filet, shipper vite devient dangereux.
- P 81 La métaphore du jeu vidéo est juste avec une nuance.
- P 81 Nuance : l'industrie ne part pas sans équipement.
- P 81 L'équipement qui rend la mort gratuite : tests, intégration continue, feature flags.
- P 81 L'équipement qui rend l'erreur gratuite inclut les feature flags, avec tests et intégration continue.

## bloc 12

- P 85 L'utilisateur retient l'idée d'un équipement (tests, intégration continue, feature flags) qui rend l'échec gratuit.
- L 91 Épiméthée distribue les qualités aux animaux et oublie l'homme, qui reste nu.
- L 91 Contradiction de l'IA : l'homme n'a pas choisi le feu, il ne restait rien du tout.
- L 91 Prométhée vole le feu et le savoir technique aux dieux pour les donner à l'homme.
- L 91 Suite souvent oubliée : même avec le feu, les hommes s'entretuent faute de savoir vivre ensemble.
- L 91 Zeus envoie deux dons supplémentaires : le respect d'autrui et le sens de la justice.
- L 91 Zeus exige que ces dons soient donnés à tous, pas à quelques spécialistes.
- P 93 Morale : la technique seule ne suffit pas, il faut aussi l'art de se coordonner.
- P 93 L'IA relie le mythe à Google : leur équipement ne se limite pas aux tests.
- P 93 L'équipement inclut des règles de coexistence : propriétaires de code, relectures, contrats entre modules respectés
- L 85 L'utilisateur évoque un mythe grec où les créatures choisissent un équipement de base (griffes, dents, poils).
- L 85 Dans la version de l'utilisateur, l'homme arrive en dernier et choisit le feu parce que c'est ce qui reste.
- L 85 Selon l'utilisateur, la civilisation découle de ce choix du feu.
- P 85 Pour l'utilisateur, l'équivalent du feu dans la création de projets, c'est agir vite et échouer souvent sans perdre
- P 85 L'utilisateur pense que cette capacité passe par le fait de trouver ce qu'on aime.
- P 85 L'utilisateur avance que l'amour de ce qu'on fait remplace la motivation par la discipline et la constance.
- L 89 L'IA corrige : le mythe est réel mais sa fin n'est pas celle que raconte l'utilisateur, et la vraie fin renforce so
- L 91 La source du mythe est le dialogue Protagoras de Platon.
- P 85 Le « feu » de l'utilisateur : agir vite et échouer souvent sans perdre motivation ni obstination.
- P 85 Thèse de l'utilisateur, contredite au bloc 13 : l'amour remplace la motivation par la discipline.
- P 93 La technique seule ne suffit pas : il faut des règles de coexistence entre les parties.

## bloc 13

- P 95 L'IA contredit l'idée de l'utilisateur selon laquelle l'amour de ce qu'on fait garantirait la discipline.
- J 97 Parallèle avec le code : un module qui casse n'abîme pas ses voisins.
- P 97 La discipline ne naît pas vraiment de l'amour.
- S 97 La discipline naît de systèmes qui rendent le prochain pas évident et léger.
- P 97 L'amour aide à tenir sur la durée, mais c'est la structure qui fait le travail au quotidien.
- L 99 Nom proposé pour le « feu » de l'utilisateur : conjectures et réfutations, d'après Popper.
- P 99 On avance en proposant et en laissant échouer contre le réel le plus tôt possible.
- L 95 Référence à Robert Vallerand, qui distingue deux formes de passion.
- L 95 La passion harmonieuse laisse la personne libre face à son activité.
- L 95 La passion obsessive confond l'identité avec l'activité : chaque échec devient une blessure personnelle.
- P 95 Aimer ce qu'on fait peut rendre l'échec plus coûteux, et non moins coûteux.
- L 95 Référence à Cal Newport, dont la thèse inverse l'ordre proposé par l'utilisateur.
- L 95 Selon Newport, la passion vient souvent après la maîtrise, pas avant.
- J 97 L'échec devient psychologiquement gratuit grâce à la même architecture que pour le code : des échecs petits et cont
- S 97 Un ticket du jour raté ne fait pas tomber l'horizon.
- J 97 L'échec contenu du ticket du jour ne touche pas l'horizon, comme un module cassé n'abîme pas ses voisins.

## bloc 14

- M 103 L'utilisateur reprend les deux dons ajoutés au mythe comme point de départ de sa question.
- P 103 Configuration de l'utilisateur : seul avec des instances Claude Code orchestratrices qui répartissent le travail à 
- P 103 Les agents peuvent être dockerisés, éphémères, et naissent sans historique ni contexte initial.
- P 103 Chaque agent reçoit seulement un contrat désambiguïsé dans un dossier d'entrée et écrit dans un dossier de sortie.
- P 103 Chaque agent a l'un de deux rôles : producteur ou juge.
- P 103 L'utilisateur rattache cette organisation aux principes SOLID.
- P 103 Question de l'utilisateur : quels mécanismes invariants, communs aux GAFAM, mettre en place dans sa configuration ?
- P 103 Au-delà de « shipper vite et rendre l'erreur peu coûteuse », l'utilisateur veut l'équivalent informatique des deux 

## bloc 15

- P 107 Les agents éphémères avec dossier d'entrée et de sortie correspondent à ce que Google appelle l'exécution hermétiqu
- P 107 Il manque surtout les deux dons de Zeus transposés en mécanismes.
- P 109 Le respect d'autrui devient la propriété : chaque agent sait ce qu'il peut toucher, et une machine le vérifie.
- P 109 La justice devient le juge impartial : même règle pour tous, appliquée par un juge qui n'a pas participé au travail
- P 109 L'IA annonce une liste de pratiques communes à ces entreprises et applicables au cas de l'utilisateur.
- P 111 Le contrat déclare son périmètre d'écriture : les dossiers modifiables et les modules utilisables.
- P 111 Un script vérifie la sortie et rejette sans discussion tout travail qui modifie un fichier hors périmètre.
- P 111 Ce périmètre est l'équivalent des fichiers OWNERS et des règles de visibilité de Bazel.
- P 111 Pour être vraiment hermétique, le contrat doit être la seule entrée de l'agent.
- P 111 Pas de lecture implicite de l'état de main ou d'un CLAUDE.md qui a pu changer entre-temps.

## bloc 16

- P 113 Le juge écrit ses critères avant que le producteur commence.
- P 113 Les tests d'acceptation sont tirés du contrat avant le travail du producteur.
- P 113 Le producteur n'a pas accès en écriture aux tests d'acceptation.
- P 113 Le juge est aveugle : il reçoit le contrat et le résultat, jamais le raisonnement du producteur, pour ne pas en êtr
- P 113 Contradiction de l'IA : un juge qui est un modèle de langage reste faillible.
- P 113 L'industrie passe d'abord les contrôles automatiques fiables : compilation, tests, périmètre d'écriture.
- P 113 La relecture, humaine ou par IA, ne vient qu'ensuite.

## bloc 17

- P 115 Un contrat = une seule petite pull request.
- P 115 Les PR entrent dans main une à la fois.
- P 115 Chaque PR se rebase sur le dernier main et relance les tests.
- J 115 Un changement de jointure est un contrat séparé traité en premier.
- P 115 L'inachevé entre éteint derrière un feature flag.
- P 117 Une erreur répétée devient un contrôle, pas une règle.
- P 117 C'est le point faible principal du système actuel de l'utilisateur.
- P 117 Les heuristiques tirées des Findings sont rarement appliquées.
- P 117 Référence : post-mortems sans coupable de Google, débouchant sur des actions concrètes.
- P 117 Actions concrètes : test, vérification automatique, barrière rendant l'erreur impossible.
- P 117 Une heuristique à mémoriser coûte de la discipline.
- P 117 Un contrôle automatique ne coûte aucune discipline.
- P 117 Règle des deux occurrences : transformer le problème en vérification dans le pipeline.
- P 117 Alternative : champ obligatoire du modèle de contrat plutôt que phrase à mémoriser.
- P 115 Un contrat produit une seule petite pull request.
- P 115 Les pull requests entrent dans main une à la fois.
- P 115 Chaque PR se rebase sur le dernier main et relance les tests avant d'entrer.
- P 115 Le travail inachevé peut entrer dans main, éteint par un feature flag.
- S 117 Principe : chaque erreur répétée devient un contrôle, pas une règle.
- S 117 L'IA juge que c'est là que le système actuel de l'utilisateur décroche le plus.
- S 117 Constat : l'utilisateur rédige des heuristiques à partir de ses Findings mais les applique rarement.
- L 117 Référence aux post-mortems sans recherche de coupable de Google, qui aboutissent à des actions concrètes.
- S 117 Exemples d'actions : un test, une vérification automatique, une barrière qui empêche de refaire l'erreur.
- S 117 Une heuristique qu'il faut se rappeler coûte de la discipline.
- S 117 Seuil chiffré : dès qu'un problème apparaît deux fois, il devient une vérification dans le pipeline.
- S 117 Autre option : en faire un champ obligatoire du modèle de contrat plutôt qu'une phrase à mémoriser.
- J 115 Tout changement de jointure est un contrat séparé traité en premier.
- P 115 Le travail inachevé entre dans main éteint par un flag.

## bloc 18

- S 119 Proposition : séparer la fusion du code et la décision.
- S 119 Le fan in de l'utilisateur mélange trois métiers : fusion du code, tri du backlog et rédaction du prochain contrat.
- S 119 Dans une grande entreprise, la fusion est mécanique et automatisée, la décision est humaine.
- S 119 Avec une file de merge automatique, le fan in ne garde que ce qui demande le jugement de l'utilisateur.

## bloc 19

- P 121 Contradiction de l'IA : SOLID est le mauvais outil pour décrire ce système d'agents.
- P 121 SOLID sert à concevoir des classes à l'intérieur d'un programme.
- P 121 Le dossier d'entrée définit les préconditions, ce qui doit être vrai avant le travail.
- P 121 Le juge vérifie les postconditions, ce qui doit être vrai après.
- P 121 Les invariants doivent rester vrais quoi qu'il arrive, par exemple le périmètre d'écriture.
- P 121 Ce vocabulaire convient mieux que SOLID à ce que l'utilisateur construit.

## bloc 20

- M 125 L'utilisateur demande une reformulation sous un autre angle pour mieux retenir.
- M 129 L'IA reprend tout avec une seule image : un chantier de maçonnerie.
- P 131 Les agents éphémères sont des ouvriers intérimaires sans souvenir, qui repartent le soir pour toujours.
- P 131 L'orchestrateur est le chef de chantier.
- P 131 Le contrat est le bon de travail, la seule chose que reçoit l'ouvrier.
- P 133 Premier principe : chacun dans sa zone balisée ; l'électricien ne touche pas à la plomberie.
- P 133 Un travail hors zone est refusé quelle que soit sa qualité.
- P 133 Le bon de travail dit où l'ouvrier peut agir, pas seulement ce qu'il doit faire.
- P 133 L'ouvrier ne travaille qu'avec son bon : deviner à partir de ce qui traîne mène à une construction fausse.
- P 135 Deuxième principe : l'inspecteur fixe ses normes avant la première pierre.
- P 135 Le maçon ne peut pas réécrire les normes.
- P 135 L'inspecteur juge le résultat, pas les explications du producteur.
- P 135 L'inspecteur commence par ses instruments (niveau, fil à plomb) avant de donner son avis d'expert.
- P 135 Les instruments sont les tests automatiques.
- P 135 L'avis d'expert est la relecture par une IA ou par l'utilisateur, en dernier car le plus faillible.
- P 137 Troisième principe : on monte les angles d'abord, puis on remplit rang par rang.
- P 137 On ne construit jamais trois murs séparément en espérant qu'ils se raccordent à la fin.
- P 137 Les angles sont les jointures, traitées en premier et seules.
- P 137 Un rang à la fois avec vérification de l'aplomb correspond à une petite pull request intégrée à la fois.
- P 137 Une pièce derrière une porte condamnée est l'image du feature flag.
- P 139 Quatrième principe : on répare la marche au lieu d'afficher un panneau ; le panneau, ce sont les heuristiques écrit
- P 139 La bonne réponse à une erreur répétée est un dispositif physique, pas un avertissement.
- L 139 Référence : le poka-yoke (détrompeur) de Toyota.
- P 139 Le détrompeur rend l'erreur physiquement impossible, comme une prise à sens unique.
- J 141 Cinquième principe : au fan in, l'utilisateur mélange fusion du code, plans du lendemain et tri des tâches.
- P 141 La fusion est un geste mécanique à confier à une file de fusion automatique.
- J 141 L'attention de l'utilisateur doit aller aux plans, à ce qui demande son jugement.
- P 143 SOLID, c'est l'art de tailler une pierre, pas le contrat entre corps de métier.
- P 143 Entre corps de métier, on utilise un cahier des charges qui dit trois choses.
- P 143 Précondition illustrée : une dalle sèche et de niveau à l'arrivée de l'ouvrier.
- P 143 Postcondition illustrée : un mur d'aplomb au départ de l'ouvrier.
- P 143 Invariant illustré : on ne touche pas aux poutres porteuses.
- P 143 Ce cahier des charges est la conception par contrat de Meyer : préconditions, postconditions, invariants.
- S 139 Référence au poka-yoke de Toyota : un dispositif qui rend l'erreur impossible.
- S 141 Image du chantier : au fan in, l'utilisateur fait en même temps la fusion, les plans du lendemain et le tri des tâc
- S 141 Le temps d'attention humain doit aller aux plans, à ce qui demande du jugement.
- P 137 Première image du feature flag : la pièce à la porte condamnée.

## bloc 21

- P 147 L'utilisateur dit avoir retenu le « bureau des contrats » et la conception par contrat de Meyer.
- M 147 L'utilisateur reproche à l'IA d'avoir noyé le feature flag dans le troisième principe.
- P 151 L'IA corrige : elle avait dit « bureau de contrôle », pas « bureau des contrats ».
- P 151 Le bureau de contrôle est le juge, celui qui inspecte.
- P 151 Le contrat est le bon de travail reçu par l'ouvrier.
- P 151 Fusionner les deux noms revient à fusionner les deux rôles.
- P 151 Tout l'intérêt est de séparer celui qui écrit la commande de celui qui vérifie le travail.

## bloc 22

- M 153 L'IA reconnaît avoir noyé le feature flag et l'explique seul.
- P 155 Définition : interrupteur dans le code autour d'une nouvelle fonctionnalité.
- P 155 Le code est intégré et en production mais éteint.
- P 155 L'interrupteur se règle par configuration, sans modifier le code.
- P 155 On allume quand prêt, on éteint immédiatement en cas de casse.
- P 157 Le flag sépare deux gestes confondus.
- P 157 Déployer = mettre le code en production.
- P 157 Publier = rendre le code actif.
- P 157 Sans flag, déployer et publier coïncident : on n'intègre que du travail fini.
- P 157 D'où les branches longues et les fusions douloureuses.
- P 157 Avec flag, intégration quotidienne de l'inachevé, main reste sain.
- P 159 Image du chantier : pièce construite derrière une porte condamnée, raccordée mais fermée.
- P 159 En cas de problème on referme la porte sans démolir.
- P 161 Usage 1 : intégrer du travail inachevé.
- P 161 Usage 2 : tester sur une partie des utilisateurs.
- P 161 Usage 3 : arrêt d'urgence d'une fonctionnalité en production.
- L 161 Référence : Feature Toggles, de Pete Hodgson, sur le site de Martin Fowler.
- P 163 Pour l'utilisateur, le flag rend possible le travail sur le tronc.
- J 163 Exemple : livrer une partie incomplète de la brique pilotage, fusionnée et éteinte, sans gêner les autres briques.
- P 165 Revers : un flag oublié devient une dette, voire une bombe.
- P 165 Exemple Knight Capital (2012) : réutilisation d'un vieux flag.
- P 165 Un serveur resté sur l'ancien code a réactivé une logique morte.
- P 165 Chiffre : environ 440 millions de dollars perdus en 45 minutes.
- P 165 Règle invariante : chaque flag a un propriétaire et une date de retrait.
- P 165 Supprimer flag et ancien code une fois la fonctionnalité entièrement allumée.
- P 165 Proposition : invariant de contrat, tout flag créé déclare sa date de suppression.
- S 157 Sans flag, les branches restent ouvertes des semaines.
- S 163 Exemple : livrer le soir une partie incomplète de la brique pilotage Scrum, fusionnée et éteinte.
- L 165 Chiffres Knight Capital (2012) : environ 440 millions de dollars perdus en 45 minutes à cause d'un flag réutilisé.
- S 165 Chaque flag a un propriétaire et une date de retrait.
- P 155 Définition : un interrupteur dans le code autour d'une fonctionnalité nouvelle.
- P 155 Le flag se règle par configuration, sans modifier le code.
- P 155 On allume quand c'est prêt, on éteint immédiatement en cas de casse.
- J 157 Le flag sépare déployer (mettre en production) et publier (rendre actif).
- P 157 Sans flag, on n'intègre que du fini, d'où des branches longues et des fusions douloureuses.
- J 157 Avec un flag, chaque jour un morceau inachevé est intégré, main reste sain.
- P 159 Image du chantier : pièce montée, raccordée et portant sa charge, mais fermée.
- P 159 Retour arrière instantané sans démolir.
- P 161 Premier usage : intégrer du travail non fini.
- S 161 Deuxième usage : tester sur une partie des utilisateurs.
- P 161 Troisième usage : arrêt d'urgence en production.
- L 161 Référence : l'article Feature Toggles de Pete Hodgson sur le site de Martin Fowler.
- J 163 Le flag est ce qui rend possible le travail sur le tronc dans le cas de l'utilisateur.
- J 163 Exemple : une partie incomplète de la brique pilotage livrée éteinte sans gêner les autres briques.
- S 165 Revers : un flag oublié devient une dette, voire une bombe.
- L 165 Exemple Knight Capital 2012 : un vieux flag réutilisé a réactivé une logique morte.
- P 165 Flag et ancien code sont supprimés dès l'allumage complet.
- J 165 Proposition : faire de la date de suppression du flag un invariant du contrat.

## bloc 23

- P 173 L'IA propose trois couches de contrôle au lieu de deux.
- L 175 Référence : Michael Bolton et James Bach distinguent checking et testing.
- P 175 Le squelette est le checking : confirmation mécanique, oui ou non, sans interprétation.
- P 175 Le squelette correspond à la vérification : construit-on bien la chose, conforme à ce qui est écrit ?
- P 175 Les contrôles de squelette ont quatre propriétés : déterministes, binaires, peu coûteux, bloquants.
- P 175 Un échec de squelette arrête tout, sans discussion.
- P 175 Squelette du rédacteur : contrat complet, périmètre d'écriture et date de retrait des flags.
- P 175 Squelette du producteur : compilation, respect de la zone, tests qui passent.
- P 175 Squelette du juge : le verdict cite les critères du contrat au bon format.
- P 177 La chair humaine est le testing : exploration et jugement, irréductibles à une règle.
- J 177 La chair correspond à la validation : construit-on la bonne chose, conforme à l'intention et au réel ?
- L 177 Référence : la distinction de Barry Boehm entre vérification et validation.
- J 177 Le squelette vérifie la conformité au contrat, la chair valide la conformité à l'horizon.
- M 169 L'utilisateur constate que le nommage est décisif dans tout projet.
- P 169 L'utilisateur propose deux types de contrôle : sur le squelette et dans la chair.
- P 169 Le squelette désigne les scripts automatiques, mécanisables.
- P 169 Les contrôles de squelette et de chair existent pour le rédacteur du contrat, le producteur et le juge.
- P 169 La chair comprend les contrôles qui demandent l'attention humaine.
- S 169 La chair comprend aussi, pour l'utilisateur, des tests écrits en amont et mesurés qui alimentent une base de donnée
- S 169 Ces mesures doivent servir à des statistiques et à un modèle prédictif.
- M 169 L'utilisateur avoue un problème de nommage et demande à ranger, séparer et nommer ces contrôles.
- P 173 Contradiction de l'IA : la chair de l'utilisateur mélange deux choses de nature différente.
- S 169 Proposition de l'utilisateur : des tests écrits en amont, mesurés, qui alimentent une base de données.
- S 169 But visé par l'utilisateur : des statistiques menant à un modèle prédictif.
- J 177 Vérification face au contrat, validation face à l'horizon : deux contrôles qui relient travail et intention.

## bloc 24

- S 179 Les tests mesurés qui alimentent une base de données forment une troisième couche, ni squelette ni chair.
- S 179 Ces mesures sont mécaniques mais ni binaires ni bloquantes.
- S 179 Elles produisent des scores qui ne prennent sens que sur la durée.
- S 179 Noms existants : evals dans le monde de l'IA, télémétrie en exploitation.
- S 179 Nom proposé pour cette troisième couche : les signes vitaux.
- S 179 Image : le pouls et la tension montrent une tendance, ils ne disent pas si le patient est vivant.
- S 181 Le juge IA appartient à la couche des signes vitaux.
- S 181 Le juge IA est automatique mais non déterministe : deux passages peuvent donner deux verdicts différents.
- S 181 Le premier signe vital à mesurer est le juge lui-même.
- S 181 Méthode : rejuger à la main de temps en temps un travail déjà jugé et noter les accords.
- S 181 Le taux d'accord indique jusqu'où on peut faire confiance au juge.
- S 183 Contradiction de l'IA : le modèle prédictif est une belle cible, mais lointaine.
- S 183 Ordre de grandeur : il faut des centaines de contrats mesurés avant qu'une prédiction ait du sens.
- S 183 Commencer par des statistiques descriptives : taux de rejet par type de contrat, nombre de reprises, contrats qui d
- S 183 Ces statistiques servent dès la deuxième semaine.
- S 187 Résumé : le squelette vérifie et bloque.
- S 188 Résumé : les signes vitaux mesurent et informent.
- S 189 Résumé : la chair valide et décide.

## bloc 25

- P 193 L'utilisateur veut approfondir la rédaction des contrats et le jugement.
- J 193 Chaîne de l'utilisateur : son intention passe à l'orchestrateur, qui fait naître un agent créateur de contrats.
- P 193 Les contrats vont à un nombre donné de producteurs, puis des juges jugent le résultat.
- P 193 L'utilisateur part du fait que l'IA n'est pas déterministe.
- P 193 Le rédacteur du contrat a lui aussi besoin de scripts de squelette.
- J 193 La chair du rédacteur vérifie si le contrat sert l'horizon.
- P 193 Les mesures accumulées permettraient d'écrire de nouveaux tests mécaniques à partir des erreurs répétées.
- J 193 La chair du producteur demande si son travail est linéagé à l'horizon.
- S 193 Les signes vitaux du producteur comptent les erreurs définies en amont et les versent dans une base de données.
- P 193 L'utilisateur voit les trois couches répétées pour chaque rôle de la chaîne.
- P 193 Récursion : le rédacteur du contrat a lui-même son rédacteur, son producteur et son juge.
- M 193 L'utilisateur demande de la forme : il comprend confusément mais n'arrive pas à nommer.
- P 197 L'IA simplifie : il n'y a pas trois rôles mais un seul, répété trois fois.
- P 199 Le motif unique : chaque agent reçoit un contrat, produit un artefact et se fait juger.
- P 199 Seule la nature de l'artefact change d'un rôle à l'autre.
- J 199 Le contracteur produit un contrat, et son propre contrat est l'intention de l'utilisateur.
- P 199 Le producteur produit un livrable à partir du contrat écrit par le contracteur.
- P 199 Le juge produit un verdict, et son contrat, ce sont les critères d'acceptation.
- P 199 Tout le monde est un producteur sous contrat.
- J 199 C'est la logique de la chaîne nilpotente : chaque document est produit à partir du précédent et jugé par rapport à 
- S 193 Le contracteur crée des contrats pour un nombre donné de producteurs.
- S 193 Idée de l'utilisateur : utiliser l'historique des erreurs pour écrire des scripts automatiques.
- J 199 Le motif unique producteur sous contrat rejoint la chaîne nilpotente de l'intention.

## bloc 26

- P 201 Grille : chacun des trois artefacts passe par les trois couches de jugement.
- P 205 Squelette du contrat : il est complet et ses critères d'acceptation sont écrits.
- J 205 Squelette du contrat : il porte l'identifiant de son épique parente.
- P 205 Squelette du contrat : aucun contrat parallèle n'a le droit d'écrire dans les mêmes fichiers.
- J 206 Chair du contrat : l'utilisateur se demande si le contrat sert vraiment l'horizon.
- S 207 Signes vitaux du contrat, mesurés en aval : contrats qui débordent, à redécouper, ou aux livrables rejetés.
- P 211 Squelette du livrable : compilation, tests, respect du périmètre.
- J 212 Chair du livrable : examen occasionnel par l'utilisateur de la conformité à l'intention.
- S 213 Signes vitaux du livrable : taux de rejet et nombre de reprises.
- P 217 Squelette du verdict : format correct et chaque décision cite un critère du contrat.
- P 218 Chair du verdict : re-vérification occasionnelle d'un verdict déjà rendu.
- S 219 Signes vitaux du verdict : taux d'accord entre le juge et l'utilisateur.
- S 207 Signes vitaux du contrat : contrats qui débordent, contrats redécoupés, livrables rejetés.
- S 212 La chair du livrable est un examen humain occasionnel.
- S 219 Signe vital du verdict : le taux d'accord entre le juge et l'utilisateur.
- J 205 Le squelette du contrat vérifie l'identifiant de l'épique parente.
- J 206 La chair du contrat : l'humain juge s'il sert l'horizon.
- J 212 La chair du livrable : conformité à l'intention.

## bloc 27

- M 221 La grille de l'utilisateur fait apparaître deux découvertes.
- I 221 Le lien avec l'horizon se coupe en deux.
- I 221 Vérifier que le lien existe relève du squelette : le champ « épique parente » est rempli et pointe vers une épique 
- I 221 Juger si ce lien est juste relève de la chair (jugement humain).
- S 221 La qualité d'un rôle se mesure chez le rôle suivant.
- P 221 Exemple : un mauvais contrat se voit aux échecs du producteur.
- S 221 Question clé de la base de données : pour chaque échec, la faute revient-elle au contrat, au producteur ou au juge 
- S 221 Sans ce marquage, les statistiques mélangent tout.
- S 221 La qualité d'un rôle se mesure chez le rôle suivant.
- S 221 Chaque échec doit être attribué : contrat, producteur ou juge.
- M 221 L'IA annonce deux découvertes issues de la grille.
- J 221 Le lien avec l'horizon se coupe en deux : existence et justesse.
- J 221 L'existence du lien relève du squelette.
- I 221 Contrôle concret : le champ épique parente est rempli et pointe vers une épique réelle.
- J 221 La justesse du lien relève de la chair.
- J 221 Un mauvais contrat se révèle par les échecs du producteur.
- S 221 Sans attribution de la faute, les statistiques sont confuses.

## bloc 28

- P 223 Une erreur est d'abord repérée dans la chair, puis comptée dans les signes vitaux.
- P 223 Fréquente et exprimable en règle, l'erreur devient de l'os, un contrôle automatique.
- P 223 Le système se durcit avec l'expérience.
- P 225 Contradiction de l'IA : un juge pour chaque juge mène à une régression infinie.
- L 225 Référence à la question latine « qui gardera les gardiens ».
- P 225 La récursion exige deux points d'arrêt.
- P 225 Premier arrêt : le squelette n'a pas besoin de juge, un script déterministe se teste une fois.
- P 225 Second arrêt : la chair s'arrête à l'utilisateur.
- P 225 Le juge du juge n'est pas un nouvel agent : ce sont les signes vitaux plus l'échantillonnage humain.
- P 225 Un seul niveau de méta, jamais deux.
- S 225 Au-delà, la grille coûterait plus cher que le travail qu'elle protège.
- P 227 Résumé : un motif, trois artefacts, trois couches, un mouvement (l'ossification) et deux points d'arrêt.
- S 223 Quand elle revient souvent et peut s'exprimer comme une règle, elle devient un contrôle automatique (de l'os).
- S 225 Contradiction de l'IA : donner un juge à chaque juge mène à une régression infinie.
- S 225 Il faut deux points d'arrêt à la récursion.
- S 225 Premier point d'arrêt : le squelette n'a pas besoin de juge, un script déterministe se teste une fois.
- S 225 Second point d'arrêt : la chair s'arrête à l'utilisateur.
- S 225 Le juge du juge = signes vitaux + échantillonnage humain, pas un nouvel agent.
- S 225 Règle : un seul niveau de méta, jamais deux.
- S 225 Sinon la grille de contrôle coûte plus cher que le travail qu'elle protège.
- S 227 Résumé chiffré : un motif, trois artefacts, trois couches, un mouvement, deux points d'arrêt.
- S 223 Ossification : une erreur passe de la chair aux signes vitaux puis au contrôle automatique.

## bloc 29

- M 229 L'IA propose de mettre la grille sur un Whiteboard.
- M 233 L'utilisateur accepte.
- M 239 La grille est publiée sur un Whiteboard (lien d'artefact).
- J 241 En haut du tableau : la chaîne de l'intention aux juges, avec le contrat de chacun.
- J 241 Au centre : croisement trois artefacts × trois couches.
- J 241 En bas : l'ossification et les deux points d'arrêt.
- M 243 Les références d'auteurs sont omises du tableau pour la lisibilité.

## bloc 30

- L 265 Le chapitre de Meyer fonde préconditions, postconditions et invariants.
- M 267 L'IA reconnaît que son premier conseil répondait à la question de départ, plus à celle d'arrivée.
- L 269 Contradiction : aucun livre ne traite des agents éphémères qui se jugent.
- L 269 Les textes cités portent sur des équipes humaines.
- J 269 La grille de l'utilisateur fait la traduction des équipes humaines vers les agents.
- M 247 L'utilisateur se demande si la conversation a réduit les dimensions ou digressé.
- M 247 Impression que la conversation converge vers le contrat.
- M 247 Question : la conversation s'est-elle orientée vers un livre ?
- L 247 Demande d'un parcours de la conversation et d'un livre prioritaire.
- M 251 La conversation n'a pas convergé vers un livre du tableau.
- M 251 Glissement du découpage d'un système au jugement du travail d'autrui.
- M 251 Contradiction : la conception par contrat vient de l'IA, pas de la première image.
- L 251 Aucun livre du tableau initial ne traitait du contrat.
- L 255 Étape 1, découpage : Simon et Alexander ajoutés comme racines.
- L 255 Rappel du conseil de ne pas commencer par Suh.
- J 257 Rappel de la loi de Hyrum.
- J 257 Rappel du cas des trois agents en worktrees.
- P 259 Étape 3, philosophie de l'erreur : technique et règles de coexistence.
- P 259 Rappel : tests, intégration continue, feature flags.
- M 261 Étape 4, jugement : le centre de gravité s'y est fixé.
- J 261 Rappel des trois couches, rapprochées de Boehm et de Bolton et Bach.
- M 261 Point d'arrivée : la grille et l'ossification.
- M 263 Orientation dominante : vérifier un travail produit sous contrat.
- L 263 Livre prioritaire : Software Engineering at Google, seul à couvrir les étapes 2 à 4.
- L 263 Le livre est gratuit en ligne.
- L 263 Lecture ciblée : tests, revue de code, intégration continue.
- L 265 Object-Oriented Software Construction : volumineux et daté, lire seulement le chapitre sur le contrat.

## bloc 31

- I 273 L'utilisateur est le producteur de l'intention.
- I 273 Un protocole IA désambiguïse l'intention et la formalise en DoD.
- I 273 La DoD finalisée est accompagnée d'un contrat au sens de Meyer.
- P 273 La DoD passe dans 3 instances Claude indépendantes munies d'une grille de 52 rôles de l'IT.
- P 273 Chaque instance répond à la question : quels rôles peuvent réaliser cette DoD ?
- P 273 On regroupe les trois raisonnements pour composer une équipe de producteurs.
- P 273 Exemple d'équipe : un data ingénieur, un développeur front-end et un expert CI.
- P 273 Trois nouvelles instances Claude rédigent un contrat Meyer pour chacun des trois rôles.
- P 273 Une boucle cherche à désambiguïser davantage chaque contrat rédigé.
- P 273 Une fois les contrats déposés au bon endroit, on lance les trois producteurs.
- P 273 Quand les producteurs ont fini, on lance les juges et les tests.
- P 273 Le travail de tous est ensuite intégré dans une branche commune sans qu'ils se marchent dessus.
- P 273 L'intégration respecte les règles de propriété et de respect.
- P 273 Si la fonctionnalité est finie, on lui met un feature flag (ordre que l'IA contestera).
- S 273 Sinon, la fonctionnalité a ouvert de nouveaux problèmes et le retard s'accumule.
- M 273 L'utilisateur demande l'avis de l'IA sur la chaîne proposée.
- S 273 Exemple de composition d'équipe : trois rôles de producteurs.
- S 273 L'utilisateur prévoit le cas où la fonctionnalité ouvre de nouveaux problèmes et prend du retard.
- I 273 L'utilisateur se place comme producteur de l'intention.
- I 273 Un protocole IA désambiguïse l'intention et formalise une DoD.
- J 273 La DoD est accompagnée d'un contrat à la Meyer : passage de l'intention au travail.
- P 273 Trois instances indépendantes évaluent la DoD contre une grille de 52 rôles IT.
- P 273 Les trois raisonnements sont regroupés pour composer une équipe de producteurs.
- P 273 Exemple d'équipe : data ingénieur, développeur front-end, expert CI.
- J 273 Trois nouvelles instances rédigent un contrat par rôle.
- P 273 Boucle de désambiguïsation des contrats rédigés.
- P 273 Les producteurs sont lancés une fois les contrats déposés.
- P 273 Les juges et tests sont lancés après les producteurs.
- J 273 Intégration de tous les travaux vers une branche commune sans se marcher dessus.
- P 273 Intégration dans le respect des règles de propriété.
- J 273 L'utilisateur pose le flag sur une feature finalisée.
- S 273 Sinon, de nouveaux problèmes et du retard apparaissent.
- M 273 L'utilisateur demande l'avis de l'IA sur sa chaîne.

## bloc 32

- P 277 La chaîne proposée reprend presque tout ce qui a été vu, dans un ordre globalement juste.
- P 277 Elle a un défaut de structure à l'étape des rôles et trois défauts d'ordre.
- P 279 Défaut principal : découper par rôle, c'est découper par compétence, pas par jointure.
- P 279 Les métiers existent chez les humains parce qu'apprendre coûte cher ; un agent Claude n'a pas ce coût.
- P 279 Le data ingénieur et le développeur front-end sont le même modèle avec deux consignes.
- P 279 Partir des rôles importe inutilement la loi de Conway.
- P 279 Les contrats suivraient les métiers au lieu de suivre l'architecture.
- P 279 Une fonctionnalité découpée par métier traverse les couches et fabrique des jointures.
- P 279 Ordre inverse proposé : découper la DoD par périmètre d'écriture (module), puis attacher un rôle à chaque contrat.
- P 279 Le rôle devient un détail du contrat, pas son origine.
- P 281 Trois instances du même modèle ne donnent pas trois avis indépendants.
- P 281 Mêmes poids, donc mêmes biais.
- P 281 Le vote réduit le hasard, pas l'erreur systématique.
- P 281 Pour de la vraie diversité, varier les angles : minimum de rôles, risques, jointures.
- P 281 Autre option : utiliser des modèles différents.
- J 279 Découper par rôle fabrique des jointures.
- J 279 Ordre inverse : découper par périmètre d'écriture puis attacher un rôle.
- J 279 Le rôle est un détail du contrat, pas son origine.

## bloc 33

- P 285 Défaut d'ordre : il manque le contrat de la jointure, à fixer avant les producteurs parallèles.
- P 285 Chez Meyer, l'interface est justement le contrat.
- P 286 Défaut d'ordre : les critères des juges doivent exister avant le travail des producteurs.
- P 286 L'exécution des juges vient après, mais leurs tests sont tirés de la DoD lors de la rédaction des contrats.
- P 287 Défaut d'ordre : l'utilisateur pose le feature flag à l'envers, une fois la fonctionnalité finie.
- P 287 Le code entre éteint dans la branche commune dès le premier jour, même inachevé.
- P 287 Une fois fini, on allume puis on retire le flag.
- P 287 En cas de problème, le flag reste éteint pendant la correction et main reste sain.
- P 289 La boucle de désambiguïsation des contrats a besoin d'une condition d'arrêt de squelette, sinon elle tourne indéfin
- P 289 Conditions d'arrêt : plus de question ouverte, tous les champs remplis, nombre maximum de tours.
- S 289 Point d'économie : la chaîne mobilise une douzaine d'instances même pour un petit ticket.
- P 289 Voie courte : un seul contrat et un seul producteur quand la DoD ne touche qu'un module.
- P 289 Le circuit complet est réservé aux DoD qui traversent plusieurs modules.
- S 289 Les signes vitaux indiqueront où placer le seuil entre voie courte et circuit complet.
- S 289 Critères d'arrêt : plus de question ouverte, champs remplis, nombre maximum de tours.
- S 289 Coût : la chaîne mobilise une douzaine d'instances, même pour un petit ticket.
- S 289 Les signes vitaux fixent le seuil entre voie courte et circuit complet.
- S 289 La boucle de désambiguïsation a besoin d'une condition d'arrêt mécanique.
- J 285 Il manque le contrat de jointure, fixé avant les producteurs.
- J 285 Chez Meyer, l'interface est le contrat.
- J 287 Correction : le flag se pose dès le premier jour, pas à la fin.
- S 289 Voie courte quand la DoD ne touche qu'un module.
- J 289 Circuit complet réservé aux DoD qui traversent plusieurs modules.

## bloc 34

- I 293 Étape 1 corrigée : l'utilisateur formule l'intention, l'IA la désambiguïse, l'utilisateur valide la DoD.
- I 293 La validation de la DoD par l'utilisateur relève de la chair.
- J 294 Étape 2 : découper la DoD par périmètre d'écriture et identifier les jointures.
- J 295 Étape 3 : rédiger d'abord le contrat de chaque jointure et les critères des juges.
- P 295 Puis rédiger les contrats des producteurs, chacun avec un rôle attaché.
- P 296 Étape 4 : les producteurs travaillent en parallèle.
- P 297 Étape 5 : les juges exécutent les tests et rendent leur verdict.
- P 298 Étape 6 : fusionner une branche à la fois, derrière un flag éteint.
- S 299 Étape 7 : allumer le flag ou ouvrir de nouveaux tickets.
- S 299 Fin de la chaîne : allumer le flag ou ouvrir de nouveaux tickets.
- I 293 Étape 1 : intention formulée, désambiguïsée, DoD validée par l'humain (chair).
- J 294 Étape 2 : découpage par périmètre d'écriture, jointures identifiées.
- J 295 Étape 3a : contrats de jointure et critères des juges d'abord.
- P 295 Étape 3b : contrats des producteurs avec rôle attaché.
- P 296 Étape 4 : production en parallèle.
- P 297 Étape 5 : les juges exécutent et rendent leur verdict.
- J 298 Étape 6 : fusion une par une derrière un flag éteint.
- J 299 Étape 7 : allumer le flag ou renvoyer de nouveaux tickets au pilotage.
