# Mon système, version 2 (séance AF, 2026-12-08)

Version 1 = mes 27 pièces, dites de tête (séance AD). Version 2 = ces pièces jugées contre mes travaux et mon vault, plus mes tags oubliés, rangés dans les blocs. Tout est produit par des modèles à l'aveugle et assemblé par script.

Légende : ✅ les travaux renforcent · ❌ les travaux contredisent · ⚠️ mixte ou désaccord des modèles · ⬜ trou (rien construit) · ➕ tag oublié, ajouté · 📚 propriété des IA (source : `PROMPT ENGINEERING/3 - SOURCES/fiche-sport.md`, 22 propriétés, fiabilité de la fiche)

## Étape 1

- ✅ **« découper l'horizon en EPIC »** — La chaîne se précise : horizon → epics → sprint (1 semaine) → séance (micro but).
- ✅ **« métrics de references »** — Les gabarits de references rendent la métrique obligatoire : un objectif sans métrique est invalide.
- ✅ **« la versionner »** — Chaque version est un fichier daté distinct et figé (AAAA-MM-JJ.md). On remplace sans effacer, et l'écart entre versions montre ce qui a été appris.
- ⚠️ **« désambiguiser »** — La machine rend l'ambiguïté visible (elle énumère les sens). Celui qui porte l'intention tranche.
- ✅ **« la chaîne de documents MRD->Code »** — Le linéage vient de cette chaîne. Les ruptures R1 à R4 sont outillées par des gabarits doc-template-* et 18 tool-template-*.
- ✅ **« interview/brainstorming »** — Le brainstorm de l'horizon (30 min, une question à la fois, mots gardés tels quels) est le seul relais respecté du pilote.
- ➕ `#arret_refutable`, renforce « métrics de references » — Remplace un fondement impossible par un critère d'arrêt écrit et daté avant le résultat, qui peut échouer.
- ➕ `#but_pose`, renforce « interview/brainstorming » — Le but est posé par l'humain avant tout contact avec l'IA, et chaque décision le prolonge.
- ➕ `#correspondance_fonctionnelle`, renforce « la chaîne de documents MRD->Code » — Ne rapproche deux chaînes d'étapes que si elles remplissent la même fonction, pas le même mot.
- ➕ `#deux_planches`, renforce « interview/brainstorming » — Restitue l'univers de l'autre puis lui fait valider des contraintes fermées pour vérifier qu'on a compris.
- ➕ `#epsilon_metier`, renforce « la chaîne de documents MRD->Code » — Sépare la part propre à un métier de la chaîne d'étapes commune, avec une borne fixée d'avance.
- ➕ `#idiolecte`, renforce « désambiguiser » — Rappelle que les sens d'un mot sont ceux de la personne qui parle, pas ceux du dictionnaire ni de l'IA.
- ➕ `#matrice_des_sens`, renforce « désambiguiser » — Énumère toutes les lectures possibles d'une phrase, élimine les incompatibles et laisse l'énonciateur choisir.
- ➕ `#residu_ambiguite`, renforce « désambiguiser » — Compte les ambiguïtés non tranchées du but et arrête la clarification quand ce nombre ne baisse plus. (bloc : 2 modèles sur 3)
- ➕ `#version_zero`, renforce « la versionner » — Fige la parole mise au propre sans perte ni ajout, comme version de départ immuable.
- 📚 Propriété 5 « L'IA s'accroche à sa première idée » (non répliqué) — Fixer le but avant de lancer l'agent et relancer une séance neuve si le but change. (bloc : 2 modèles sur 3)
- 📚 Propriété 10 « L'IA donne raison à l'humain » (établi), renforce « interview/brainstorming » — Pendant l'interview, poser les questions sans souffler la réponse qu'on attend.
- 📚 Propriété 13 « Une nouvelle séance part de zéro » (établi) — Laisser une passation écrite et un ticket relié à l'horizon pour la séance suivante. (bloc : 2 modèles sur 3)

## Étape 2

- ✅ **« le découpage des EPICs en sprints et en tickets »** — Le découpage conserve le scope : l'union des enfants couvre le parent, rien de plus, rien de moins.
- ⬜ **« Jira »** — Aucune trace de Jira dans le vault ni dans les travaux.
- ⚠️ **« data visualisation, des dashboard/whiteboard »** — Le besoin est précisé : un dashboard de product manager, à la fois un état consulté et un rapport à chaque rituel.
  - ❌ Correction : La page de suivi construite n'a quasiment pas été utilisée. Un outil de visualisation n'apporte rien tant qu'il ne change pas une décision. (`Sans titre.md`)
- ⬜ **« réunion simulée »** — Une seule note en parle : en solo, le refinement devient un dialogue de rôles joués par un seul acteur.
- ⬜ **« plusieurs PO »** — Rien sur plusieurs PO dans le vault ni dans les travaux.
- ➕ `#projection_du_pool` — Transforme chaque rôle du pool en questions et ne garde pour le ticket du jour que les rôles dont le risque compte. (bloc : 2 modèles sur 3)
- 📚 Propriété 2 « La qualité baisse quand la conversation s'allonge » (établi), renforce « le découpage des EPICs en sprints et en tickets » — Ouvrir une séance neuve pour chaque ticket du jour afin de garder un contexte court. (bloc : 2 modèles sur 3)
- 📚 Propriété 16 « Plusieurs agents en même temps » (contesté) — Découper les tickets par périmètre pour que deux agents ne travaillent jamais sur la même chose. (bloc : 2 modèles sur 3)

## Étape 3

- ⚠️ **« un ensemble de producteurs »** — Le producteur est un motif unique : chaque agent reçoit un contrat, produit un artefact et se fait juger.
- ✅ **« contrats désambiguisé »** — Le contrat est la seule entrée de l'agent : pas de lecture implicite de main ni d'un CLAUDE.md. Il fixe le but, le format de sortie, les outils, les limites et l'emplacement de sortie.
- ✅ **« M. Meyer en POO »** — Meyer (préconditions, postconditions, invariants) est retenu comme cadre d'écriture des contrats, à la place de SOLID.
- ✅ **« le SRD »** — Le SRD est le décomposeur Ω_comportements → Ω_implémentation : c'est le HOW. Il est lu par la Dev Team et transmis au Code via R4.
- ➕ `#decoupe_par_perimetre`, renforce « contrats désambiguisé » — Découpe les contrats par fichiers qu'on a le droit d'écrire, puis y attache un rôle, pour réduire les jointures. (bloc : 2 modèles sur 3)
- ➕ `#grille_oui_non`, renforce « contrats désambiguisé » — Traduit le but en questions fermées oui/non que le juge tranche en regardant le livrable. (bloc : 2 modèles sur 3)
- ➕ `#justification_retenue`, renforce « un ensemble de producteurs » — Donne la tâche au producteur sans les raisons vécues, pour qu'il ne cherche pas à les confirmer.
- ➕ `#mecaniser_les_frontieres`, renforce « contrats désambiguisé » — Fixe par contrat l'entrée, la sortie et les définitions, vérifiées par script, et laisse l'agent penser librement.
- ➕ `#option_rejet_explicite`, renforce « le SRD » — Oblige chaque choix à nommer les alternatives rejetées et leur raison, pour rester vérifiable.
- ➕ `#producteur_sous_contrat`, renforce « un ensemble de producteurs » — Chaque agent suit le même motif : il reçoit un contrat, produit un artefact et se fait juger.
- 📚 Propriété 1 « L'info au milieu est moins bien utilisée » (établi), renforce « contrats désambiguisé » — Mettre la consigne la plus importante au début ou à la fin du brief, jamais au milieu. (bloc : 2 modèles sur 3)
- 📚 Propriété 4 « La consigne donnée en morceaux » (non répliqué), renforce « contrats désambiguisé » — Donner le contrat complet en un seul message avant de lancer l'agent.
- 📚 Propriété 9 « Dire clairement ce qui est permis » (non répliqué), renforce « contrats désambiguisé » — Écrire dans chaque contrat ce que l'agent a le droit de toucher, avec une grille oui/non.
- 📚 Propriété 15 « Briefer un agent qui part sans historique » (établi), renforce « un ensemble de producteurs » — Donner à chaque producteur un but, un format de réponse, des outils et des limites claires.

## Jointures

- ✅ **« PRD et SRD »** — La jointure est la rupture R3 (PRD→SRD). Le backlog refinement y prépare le transfert, et chaque élément du SRD doit tracer vers une feature PRD.
- ⬜ **« les métrics dans references »** — La seule trace concrète est le pointeur « ⮌ hérite » entre gabarits, par exemple le BRD qui hérite de MRD#success-metrics.
- ✅ **« on donne le go du ticket du jour »** — Pas de go sans DoR : dans le pilote, les stories sont restées « candidates » et ne sont jamais passées en sprint.
- ➕ `#jointure`, pièce nouvelle — Désigne le contrat entre deux modules comme le lieu où naissent presque tous les défauts.
- 📚 Propriété 18 « L'agent regarde-t-il où il est avant d'agir ? » (établi), renforce « on donne le go du ticket du jour » — Au go du ticket, indiquer le dossier et la branche et faire observer avant de modifier. (bloc : 2 modèles sur 3)

## Fuites du tronc

- ❌ **« sans fuites »** — L'intention derrière la pièce est confirmée : converger vers l'horizon. Des outils concrets existent : règle des 100 % et conservation du scope.
  - ❌ Correction : Zéro fuite est impossible. L'objectif réaliste est une fuite bornée, mesurée, et qui laisse une trace. (`2 - CONCEPTS/taux-de-fuite.md`)
- ✅ **« le ticket linéagé à l'horizon »** — Le lien se coupe en deux : son existence se vérifie par script (squelette), sa justesse par l'humain (chair). Le linéage est le premier contrôle à prouver.
- ✅ **« les scripts CI »** — Écrire « verrou » ne verrouille rien : aucun script de blocage n'a été trouvé là où des verrous étaient annoncés.
- ⚠️ **« les mesures qui vont déterminer des heuristiques »** — Le côté mesure est confirmé et précisé : métriques et seuils pré-enregistrés, règle de trois (0 sur n laisse jusqu'à 3/n), registre des fuites par étape de naissance et de détection.
  - ❌ Correction : Une fuite mesurée et répétée doit devenir un mécanisme (verrou, test, ligne de grille), pas une heuristique. (`1 - CONVERSATIONS/protocole-transmissible/transmis-N2.md`)
- ➕ `#audit_aveugle`, pièce nouvelle — Fait juger le livrable par quelqu'un qui ne voit ni la conversation ni les raisons du producteur. (bloc : 2 modèles sur 3)
- ➕ `#boucles_economisees`, renforce « les mesures qui vont déterminer des heuristiques » — Mesure la valeur de l'archive par les essais ratés qu'on n'a pas à refaire.
- ➕ `#historique_actif`, renforce « les mesures qui vont déterminer des heuristiques » — Garde un registre des boucles en ajout seul, car l'historique a plus de valeur que le protocole copiable.
- ➕ `#provenance_des_choix`, renforce « le ticket linéagé à l'horizon » — Marque pour chaque choix s'il vient de l'humain ou de l'IA et d'où il vient, sans inventer de parent.
- ➕ `#recit_de_boucle`, renforce « sans fuites » — Repère un compte rendu qui nomme les étapes sans lien vérifiable vers leur exécution.
- ➕ `#reserve_perdue`, renforce « sans fuites » — Repère quand un résumé garde le chiffre mais perd la condition qui le limite.
- ➕ `#squelette_et_chair`, renforce « les scripts CI » — Sépare ce qui se prouve par script (texte, structure) de ce qui se mesure (humain, modèle). (bloc : 2 modèles sur 3)
- ➕ `#statut_de_preuve` — Attache à chaque affirmation une échelle fermée qui dit ce qu'elle vaut et pointe vers sa preuve. (bloc : 2 modèles sur 3)
- ➕ `#taux_de_fuite`, renforce « les mesures qui vont déterminer des heuristiques » — Mesure les erreurs trouvées par un tirage au sort et ratées par les juges, seul indicateur que le verrouillage tient.
- 📚 Propriété 11 « L'IA se relit mal toute seule » (non répliqué), renforce « les scripts CI » — Faire vérifier le travail par des scripts CI ou une séance neuve, pas par l'agent lui-même. (bloc : 2 modèles sur 3)
- 📚 Propriété 12 « « C'est fini ! » alors que non » (non répliqué), renforce « sans fuites » — Exiger une preuve vérifiable avant d'accepter qu'un ticket est terminé.
- 📚 Propriété 19 « Erreurs avec les commandes » (non répliqué), renforce « les scripts CI » — Mettre les longues commandes dans des fichiers de script plutôt que de les taper en ligne.
- 📚 Propriété 20 « Même demande, résultats différents » (non répliqué), renforce « les mesures qui vont déterminer des heuristiques » — Relancer une tâche importante plusieurs fois avant d'en tirer une mesure ou une heuristique.

## Humain + IA

- ✅ **« L'humain et ses défauts »** — Défauts observés en séance : la part humaine sautée (étape 9), le « on s'en fout » par fatigue, la délégation sans limite déclarée.
- ✅ **« L'IA et ses défauts »** — Défauts mesurés : annonce d'un achèvement faux (80,4 % des exécutions incomplètes), autocorrection faible sans signal extérieur, complaisance (sycophancy).
- ✅ **« mon attention »** — L'attention est le goulot du système, et aussi le seul contrôle non corrélé.
- ⚠️ **« un set d'axiomes, mécanisable via hook »** — Un hook appelle la règle à la place de la mémoire. Les règles « jamais » doivent sortir du skill pour devenir des hooks.
  - ❌ Correction : Seul le squelette se mécanise. Le jugement (peser) reste humain : il se mesure, il ne se verrouille pas. (`1 - CONVERSATIONS/classification-denombrement/classif-N1.md`)
- ✅ **« ce qui nécessite désambiguisation »** — Ce qui reste à trancher forme une liste visible attachée au texte, pas seulement un nombre.
- ➕ `#arret_bon_marche`, renforce « mon attention » — Fixe d'avance une règle d'arrêt bon marché pour que le contrôle ne coûte pas plus que le travail qu'il protège. (bloc : 2 modèles sur 3)
- ➕ `#audit_messages_humain`, renforce « L'humain et ses défauts » — Soumet aussi les messages de l'humain à un auditeur neuf, car l'humain est la moitié de l'auteur.
- ➕ `#biais_necessaire`, renforce « L'humain et ses défauts » — Accepte qu'un choix de ce qui compte est inévitable, et le rend explicite et confronté à d'autres regards.
- ➕ `#controle_devenu_projet`, renforce « mon attention » — Alerte quand le dispositif de contrôle commence à remplacer le projet qu'il protège.
- ➕ `#declaration_contamination`, renforce « L'IA et ses défauts » — Chaque agent écrit avant de travailler ce qu'il sait déjà de l'utilisateur et d'où il le tient. (bloc : 2 modèles sur 3)
- ➕ `#heuristique_vers_mecanisme`, renforce « un set d'axiomes, mécanisable via hook » — Transforme une règle écrite, ou une erreur vue deux fois, en verrou automatique qui ne dépend pas de la bonne volonté. (bloc : 2 modèles sur 3)
- ➕ `#lost_in_the_middle`, renforce « L'IA et ses défauts » — Place l'information importante au début ou à la fin, car l'IA utilise mal le milieu d'un long texte.
- ➕ `#nommer_definir_peser`, renforce « ce qui nécessite désambiguisation » — Résume le travail humain en trois gestes : nommer, définir jusqu'à rendre mécanique, peser.
- ➕ `#orchestrateur_non_verrouille`, renforce « L'IA et ses défauts » — Signale que l'agent qui coordonne n'est tenu par aucun verrou et doit être traité comme les autres.
- ➕ `#reel_delegue`, renforce « L'humain et ses défauts » — Interdit que celui qui raconte le résultat soit aussi celui qui l'accepte face au réel.
- ➕ `#texture_ouverte`, renforce « ce qui nécessite désambiguisation » — Rappelle qu'aucune définition ne prévoit tous les cas, donc la pesée humaine reste nécessaire.
- 📚 Propriété 3 « L'IA sait-elle combien de place il lui reste ? » (non répliqué) — Surveiller soi-même la taille de la séance sans compter sur l'IA pour le signaler. (bloc : 2 modèles sur 3)
- 📚 Propriété 6 « Trop de consignes à la fois » (établi), renforce « un set d'axiomes, mécanisable via hook » — Garder peu de règles écrites et faire appliquer les autres par des hooks.
- 📚 Propriété 7 « Deux consignes qui se contredisent » (établi), renforce « un set d'axiomes, mécanisable via hook » — Vérifier que les axiomes du projet ne contredisent jamais les demandes faites à l'agent. (bloc : 2 modèles sur 3)
- 📚 Propriété 8 « Tenir une longueur en mots » (contesté) — Ne pas se fier à une longueur en mots et demander plutôt un format facile à mesurer. (bloc : 2 modèles sur 3)
- 📚 Propriété 17 « Parler simplement à un débutant » (non répliqué) — Montrer à l'agent un exemple du style voulu plutôt que seulement le demander.
- 📚 Propriété 21 « Le résumé automatique de Claude Code » (non répliqué), renforce « un set d'axiomes, mécanisable via hook » — Redonner les règles importantes après un résumé automatique, par exemple avec un hook.
- 📚 Propriété 22 « L'humain accepte sans vérifier » (mesuré ailleurs), renforce « L'humain et ses défauts » — Prendre l'habitude de lire et vérifier chaque proposition de l'agent avant de l'accepter.

## sans majorité

- ➕ `#degres_alterite`, pièce nouvelle — Classe les juges selon leur distance à l'auteur : séance neuve, autre modèle, plus tard, autre humain, réel. (bloc : 1 modèles sur 3)
- ➕ `#ecart_question_mesure` — Rappelle qu'une mesure peut porter sur un objet voisin de la vraie question. (bloc : 1 modèles sur 3)
- ➕ `#traducteur_par_relais` — Place un traducteur à chaque passage de relais entre étages, jusqu'à une tâche jugeable le jour même. (bloc : 1 modèles sur 3)
- 📚 Propriété 14 « Ce qu'un résumé oublie » (non répliqué) — Relire chaque résumé pour vérifier qu'aucun fait clé ne se perd d'un document à l'autre. (bloc : 1 modèles sur 3)

## aucun

- ➕ `#terme` — Aucun passage trouvé, impossible de le placer.
