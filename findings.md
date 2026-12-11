# Findings
Erreurs à ne pas répéter et faits appris. Ajouter en bas de chaque section, avec la date.

## Erreurs de la séance de cadrage (2026-11-30)
| Erreur | Effet | À faire à la place |
|---|---|---|
| 12 agents prévus, sans coût annoncé | une fenêtre d'usage de 5 h épuisée, la suivante entamée à 71 %, rien de construit | chiffrer avant de lancer, commencer par un essai court |
| Juges sans borne sur le périmètre | de nouveaux défauts à chaque tour, jusqu'à un blocage sur la *définition* de « conforme » | juger le résultat contre la demande, rien d'autre |
| Comptes rendus dans le vocabulaire des agents | l'utilisateur a perdu le fil et l'intention | dire ce qui change pour l'utilisateur, en mots simples |
| Conclusions d'agents relayées avant vérification | plusieurs annonces à rectifier ensuite | annoncer après vérification |
| Gabarit de l'utilisateur résumé dans un contrat | une rubrique perdue | citer la source, ne pas la résumer |
| Consignes d'accès incomplètes pour les agents | recherches hors du périmètre prévu | écrire les interdits avant le premier lancement |
| Simplification trop forte ensuite | `prompts/`, licence et nommage oubliés | relire les sources avant de dire « rien d'autre à créer » |

### Ratés constatés à la clôture (2026-11-30)
- Aucun but écrit dans un fichier en début de séance : la demande a été traduite dans la conversation seulement.
- Commande suivante lancée après un contrôle qui n'avait pas tourné : `workspace.json` d'Obsidian publié, puis retiré (il reste dans l'historique). Arrêter le script au premier échec avant de publier (`set -e`).
- Clôture à 84 % de contexte, au-dessus de la cible de 70 %.

### Ratés de la séance A (2026-11-30)
- `but.md` marqué « validé » alors que plusieurs passages n'avaient pas été relus par l'utilisateur : montrer le texte final exact avant d'écrire « validé ».
- Contrôle à l'aveugle du contrat sauté à l'ouverture, faute d'accord sur son coût : annoncer le coût dès la première question, et noter « sauté ».
- Conseil changé en route (petite conversation d'abord, puis la mère d'abord) : relire le premier conseil avant d'en donner un second.

### Ratés de la séance B (2026-11-30)
- Contrat écrit autour de « la mère » avant la réponse de l'utilisateur, alors que le fichier déposé en était un autre : confirmer l'objet avant d'écrire le contrat.
- « Décomposition complète » annoncée avec un bilan limité à cocher des critères : l'utilisateur a dû demander l'analyse face à `but.md`. Relire le but en entier avant de dire « fini ».
- Des déductions de la décomposition présentées comme venant de la source, invisibles pour les critères du contrat (présence de fichiers et de statuts) : marquer ce qui est déduit.

### Ratés de la séance C (2026-11-30)
- Essai de la décomposition raté (2 oui sur 6) : résumer perd les personnes, les disciplines, les phrases à retenir et les messages de l'humain. Dire à l'avance ce que la décomposition doit conserver, et tester avant de dire « écrit ».
- Aucun seuil ne s'est déclenché : clôture à 88 % pour 60 % prévus, et notes séparées pour deux blocs sur quatre. Demander la status bar avant d'écrire N2, pas à la fin.
- Agent de vérification : 68 000 tokens pour 20 000 à 40 000 annoncés, estimation non calée sur un coût déjà mesuré. Reprendre le dernier coût réel.

### Ratés de la séance D (2026-11-30)
- Un travail présenté comme nécessaire (N0 et essai, trois questions) ; interrogée, l'IA a reconnu qu'il ne l'était pas : dire d'emblée « indispensable » ou « facultatif », et ce que coûte d'attendre.
- Contrat écrit avant que l'utilisateur ait choisi entre deux options : il est devenu périmé. Faire choisir d'abord.
- Trop de choses demandées d'un coup, l'utilisateur a saturé : une seule demande à la fois.

### Ratés de la séance E (2026-11-30)
- Clôture à 70 % pour 60 % prévus : status bar non demandée avant N2, alors que le raté de C le disait déjà.
- Aucun contrat de séance : le but écrit était seulement celui du kernel. « Terminé » annoncé sans le bilan face à `but.md`.
- N1 soumis à l'accord avec une erreur de compte que le contrôle par script ne pouvait pas voir : relire les nombres et le sens avant de demander l'accord.

### Ratés de la séance F (2026-11-30)
- Clôture lancée sans avoir répondu à la question de l'utilisateur sur l'accès aux artifacts : répondre d'abord, clôturer ensuite.
- Alerte donnée dans le brief sans lire `.gitignore` (fausse), et contrat annoncé après une relecture partielle : vérifier avant d'annoncer.
- Commit parti alors que le contrôle du privé avait renvoyé un échec (mot banal, sans conséquence) : le script comptait sur `set -e`, qui n'a pas arrêté. Enchaîner par `&&` ou séparer contrôle et commit en deux appels, et lire le résultat entre les deux.

### Ratés de la séance G (2026-11-30)
- Clôture à 88 % pour 60 % prévus : status bar refusée deux fois par l'utilisateur, et l'IA a continué sans autre repère. Sans mesure, proposer la clôture après N4.
- Comptes rendus trop longs à chaque point d'arrêt : l'utilisateur lisait en diagonale. Donner fait, reste, décision en quelques lignes.
- Première écriture de N1 perdue dans un heredoc mal fermé, et une citation corrigée sans le vouloir : écrire les longs textes avec l'outil d'écriture, copier les citations depuis la source.

### Ratés de la séance I (2026-12-01)
- Contrat donné seulement dans le chat, aucun fichier de but : la clôture n'a rien d'écrit au départ à comparer. Écrire le contrat dans un fichier dès le « go », même s'il fait cinq lignes.
- Contrat promettant un bilan et des concepts tout en prévoyant de ne pas tenir : limiter le résultat attendu à ce qui tient dans la séance.
- Une « erreur de la source » mal appuyée écrite dans N1, retirée après coup ; et le contrôle par script ne porte que sur les mots cités : relire chaque accusation avant de l'écrire.

### Ratés de la séance J (2026-12-01)
- Absences écrites sans avoir tout lu (« aucun essai », « aucun taux mesuré », « les juges ont validé » recopié de N2) : lire aussi les artifacts joints, ou écrire « non trouvé dans ce qui a été lu ».
- Conseils donnés sans demander l'usage (3 termes en attente, 3 notes laissées) : l'utilisateur veut compter les conversations par concept. Demander à quoi servira le résultat avant de conseiller d'écarter.
- Clôture à 84 % pour 70 % prévus, une étape faite sans status bar ; agent de contrôle à 103 179 tokens pour environ 70 000 annoncés. Partir du dernier coût réel, puis ajouter une marge.

### Ratés de la séance K (2026-12-01)
- Essai jugé par la mémoire de l'utilisateur, sur des conversations de 80 pages : 254 066 tokens pour 1 verdict sur 20. Vérifier que le juge peut juger avant de lancer.
- Patch de skill proposé en séance contaminée, sans intention précisée, alors que l'utilisateur constatait seulement qu'il faudrait le mettre à jour. Ne jamais patcher un skill en ligne ; un constat n'est pas une demande.
- Résultats montrés sans leurs listes, donc impossibles à juger ; et status bar jamais demandée : clôture à 72 % pour 70 % prévus.

### Ratés de la séance L (2026-12-01)
- « Rien n'est écarté » jugé tenu par l'auteur, alors qu'une partie du contenu n'était que renvoyée à des lignes : contrôler par script que chaque ligne de la source se retrouve dans la décomposition, avant d'écrire « fait ».
- Reproches et absences écrits contre une source sans relecture croisée (un reproche faux, 57 codes pris pour 78) : relire chaque reproche contre la source, comme en I, avant de le soumettre.
- Clôture à 85 % pour 70 % prévus : la status bar, refusée par l'utilisateur, n'a pas été remplacée par un autre repère, malgré la leçon de G ; arrêt proposé après N4, puis le travail complet et deux agents dans la même séance.

### Ratés de la séance M (2026-12-01)
- Chiffres et schéma présentés comme un fait avant vérification, et mot « cité » non défini : c'est l'utilisateur qui a demandé un agent, puis le sens de « cité ». Définir la mesure avant de donner le chiffre.
- Réponses longues, tableaux et formulation d'intention proposés sans demande, critères 2 et 3 du contrat oubliés en route : relire le contrat avant chaque nouvelle question.
- Clôture à 84 % pour 70 % prévus : status bar demandée au dernier moment, comme en C, E, G, J et L. Quatre agents, 237 963 tokens ; estimation dépassée deux fois (un agent, puis le total des trois derniers).

### Ratés de la séance N (2026-12-01)
- Trop de texte, de tableaux et de schémas : « j'en peux plus », malgré les leçons de G et M. Une idée, un exemple concret, puis s'arrêter.
- Nom privé écrit dans `bilan-N.md` via une citation, vu à la relecture : passer le contrôle des noms avant d'écrire une citation, pas après.
- Termes définis à la place de l'utilisateur (« sans enjeu ») et exemple faux pour l'étape 3 (étapes 1 et 2 sautées) : c'est l'utilisateur qui l'a vu. Dérouler l'exemple depuis l'étape 0.

## Architecture de dossier
- Aucune définition globale de « Anthropic conformant » n'a été trouvée dans [les audits](https://github.com/tactacboomboom/audit-repo) (26/05/2026) : des checklists et des définitions locales.
- Distinguer trois origines : ce qu'Anthropic **fait**, ce qu'il **recommande**, ce que l'audit en **conclut**. Une absence observée n'est pas une règle.
- `CLAUDE.md` : moins de 200 lignes, seulement ce que Claude ne peut pas déduire du dossier. C'est une consigne, pas une garantie : une obligation stricte passe par un hook ou une règle `deny`.
- Un `CLAUDE.md` parent est hérité ; un `.claude/settings.json` parent ne l'est pas.
- Repris des audits : `prompts/`, un concept par fichier, préfixe `NN_`, arbre commenté dans le README, licence MIT.
- Écarté : README en 11 sections et hooks Python (pas de code ici) ; « pas de `.claude/settings.json` dans le repo » (Claude Code prévoit ce fichier).

## Audits : points signalés périmés au 2026-11-30
Contrôle partiel sur la doc officielle : revérifier avant usage.
- `version` dans l'en-tête d'un `SKILL.md`.
- Prefill : pré-remplir le début de la réponse de Claude.
- Champs d'un sous-agent : seuls `name` et `description` sont requis.
- Dossier `commands/` : fusionné avec les skills.

## À créer seulement si le besoin arrive
| Si… | Alors… |
|---|---|
| un skill | `.claude/skills/<nom>/SKILL.md`, puis `scripts/`, `references/`, `assets/` au besoin |
| des tests de skill | `evals/` |
| des appels à l'API | `.env.example` et `requirements.txt` |
| du code | un dossier au nom explicite et `tests/` |
| beaucoup de prompts | `registry.yaml` (titre, description, tags) |

### Séance O (2026-12-02) : premier tour du protocole IA, en bootstrap
- Faire tourner le protocole sur un petit but a plus appris que la lecture étape par étape (« faire est parfois plus profitable que réfléchir »).
- Coût fixe d'un agent : environ 45 000 tokens, quel que soit le modèle ou la taille de la tâche. Estimer : agents × 45 000, plus la lecture, plus une marge. Les juges qui lisent une conversation entière coûtent 1,25 fois plus que prévu.
- Le protocole cache un 6e moment humain (désaccords des juges à l'étape 8) ; la part de l'étape 9 a été sautée en partie (« Trop la flemme ») : P22 observé.
- Haiku juge trop gentiment (1 « non » contre 4 pour Opus sur la même note) ; l'utilisateur a donné raison à Opus partout.
- Trou de grille trouvé par le réel : aucune question sur la lisibilité des transitions.
- Contrôle de confidentialité chaîné au commit (`;`) : il a trouvé la fuite après la publication. Lancer le contrôle, lire, puis seulement commiter.
- Codes internes (G8, « conv 2 ») incompris de l'utilisateur : écrire en clair dans le chat.
- Expérience à faire : la même tâche en parallèle avec l'ancienne méthode, pour comparer vitesse, coût et fidélité au but.
- Ratés de clôture O : un nom privé publié dès l'étape 0 (`647a501`), non vu par le premier contrôle ; une décision du kernel (D2) écrite sans fichier qui l'appuie ; durée du ledger sans heures de début et de fin.

### Séance P (2026-12-03) : chaîne vierge, décomposition hors protocole
- Un agent lancé par l'outil Agent reçoit tous les CLAUDE.md, la mémoire et les noms des autres projets, quel que soit le dossier indiqué : les agents de O n'étaient pas isolés. Isoler = `claude -p --disable-slash-commands` lancé depuis un dossier hors de `00_MES-PROJETS` ; reste le CLAUDE.md global (sa règle « demander avant de modifier » : autoriser l'écriture dans le brief).
- Chaîne de dossiers vierges (bacs entrée, producteur, juge ; seul l'orchestrateur touche au projet) : réussie au premier essai, 0,72 $ pour un producteur et un juge (`seances/P-revue-de-la-seance-o/atelier/`).
- La durée horloge de la status bar inclut les pauses et le travail sur d'autres sessions : ce n'est pas le temps de travail de l'utilisateur.
- Ratés de P : aucun contrat écrit, le but d'entrée (revue de O) remplacé en route ; `/n1n4` fait in-line sur conseil de l'IA, sans dire que ses fuites ne seraient pas mesurables (vu par l'utilisateur) ; clôture à 100 % de contexte.

### Séance S (2026-12-03) : cycles 4 et 5, site versionné
- Après un push, la première lecture `curl` renvoie parfois l'ancienne page (cache Vercel) : deux fois une fausse alerte. Attendre quelques secondes et relire avant de conclure.
- « Oui à tout » sur des questions à choix (Q1 : protocole complet ou mode courant) ne tranche rien : reposer la question. Reposée en S, réponse de l'utilisateur : « mode courant ».
- Ratés de S : la status bar demandée deux fois, reçue seulement à la clôture ; « le rapport de 600 lignes » deviné (`revue-O.md`) et non confirmé par l'utilisateur ; la séance S n'a pas de dossier propre, ses cycles sont rangés dans celui de R.

### Séance T (2026-12-04) : tri des heuristiques, l'humain garant du but
- Erreur principale de l'orchestration : un orchestrateur qui écrit des briefs en langage y glisse des exigences que personne n'a validées. Boucle : but humain → code qui colle à 100 % au but → réel → révision du but. Une tâche qui ne se code pas se traite par redondance (2 agents à l'aveugle + script qui compare) : l'écart devient mesurable. Le réel ne juge le but que si le code lui a été fidèle.
- Des juges successifs renvoient toujours « à reprendre » : limiter les tours à 2 ou 3. Un seuil que le but ne tranche pas (certain contre probable) devient un champ de sortie compté par un script, pas un choix.
- Faille du protocole, étape « trancher » : quand la seule preuve donnée pour trancher une ambiguïté est la phrase ambiguë elle-même, rien n'est tranché, c'est juste reformulé (Q11 : « connaissances qui servent nos intérêts » devenu « tri, on garde seulement »). Exiger une citation autre que la phrase en cause.
- Ratés de T : briefs et scripts produits en parallèle sans format commun (les scripts ne lisaient pas la sortie) ; des noms de fichiers sources qui trompaient sur la séance (`findings-depuis-P.md` contenait S) ; une chaîne qui continuait après une sortie manquante. Fixer d'abord le contrat (formats, noms), et arrêter la chaîne au premier fichier manquant.

### Séance X (2026-12-04) : kit du système et onglet « Mon système »
- `claude -p` : le prompt doit venir avant `--allowedTools`, sinon il est pris pour un nom d'outil et rien ne part (0 $ perdu, un lancement raté).
- Juges lancés en arrière-plan (`&` puis `wait`) : leur `resultat.json` a disparu, donc pas de coût affiché. Coût retrouvé à partir des tokens des journaux `~/.claude/projects/<dossier>/*.jsonl`, avec un prix calé sur un agent dont le coût est connu. Lancer les juges un par un, ou écrire le JSON avec un chemin absolu.
- Un horizon fictif ambigu fait poser une question au testeur : le critère « sans poser de question » mesurait l'exemple, pas le mode d'emploi. Choisir un exemple sans ambiguïté, ou juger « les étapes sont suivies ».
- Kit posé par l'utilisateur dans un sous-dossier `kit/`, sans les règles du CLAUDE.md : la consigne « à la racine » ne suffisait pas. Donner le chemin complet et vérifier par script (fichiers identiques, règles comptées).

### Séance AA (2026-12-05) : protocole IA sur l'horizon, sans l'utilisateur
- Seuil « 3 modèles sur 3, citation d'une autre phrase » : 0 ambiguïté tranchée sur 24. Le texte seul ne tranche pas ses ambiguïtés ; l'utilisateur a répondu aux 14 questions fusionnées en un message.
- Juges à 12/12 pendant que la reconstruction à l'aveugle trouvait 8 écarts sur 23 : une grille qui couvre 16 phrases sur 57 rend les juges aveugles au reste. Mesurer le sens par reconstruction (lettres comparées par script) et par couverture, pas par les juges.
- Coût réel : 34 lancements, 6,62 $ (0,05 à 0,50 $ par agent), loin des 45 000 tokens fixes de O.
- Ratés : tours successifs copiés dans `donnees-tourN/` au lieu d'un commit par tour (vu par l'utilisateur) ; format de reconstruction à une seule lettre, alors que des réponses en valaient deux (3 faux silences) ; l'orchestrateur a lu les sorties pour diagnostiquer ; clôture à 80 % pour 70 % prévus.

### Séance AB (2026-12-07) : couches, schéma du système, pilote
- Un schéma qui range au même rang une brique (lancement, ticket) et un motif transversal (apprentissage) fusionne deux axes ; la troisième brique réelle était le pilotage Scrum. Tester l'orthogonalité avant de dessiner des boucles.
- Les règles d'un système ne seront jamais complètes ; la liste de ses relais, si. Un registre d'écarts « écrit avant » se construit sur les relais (ce que le pilote saute, fuite attendue), pas sur les règles.
- Compactage automatique à 234 872 tokens sans que l'utilisateur le voie : le chiffre se retrouve dans le `.jsonl` de la session (`compact_boundary`, `preTokens`).

### Séance AC (2026-12-08) : conversation du jogging, décomposition à l'aveugle
- Un sommaire découpé par tour de parole cache les sujets : 5 blocs pour 34 sujets. Couper par sujet, avec la transition : c'est ce qui dimensionne les producteurs.
- Une décomposition faite par une seule instance oublie : 10 oublis trouvés par 5 producteurs et 2 juges dans une liste de 14 surprises présentée comme complète. Dire « une passe » tant qu'aucune vérification n'a eu lieu.
- Coût d'atelier sous-estimé de moitié (3 $ annoncés, 6,62 $ réels) : un juge qui lit 5 listes et toute la conversation coûte environ 1,8 $ en Opus. Estimer chaque agent à partir de la taille de son entrée.

### Séance AE (2026-12-08) : récupération des travaux en 6 blocs
- Chercher la vision de l'utilisateur dans « le construit » : exclure toutes les copies de sa source, pas seulement la séance d'origine. La page publiée de ses mots (`site/attributs/`) donnait seule leur « oui » à 5 pièces sur 27 ; vu au contrôle du seul résultat de « Jira ».
- Juger des extraits (lignes trouvées par mots-clés) plutôt que des fichiers entiers : 1 264 paires pour 5,06 $ avec 2 modèles ; Opus coûte environ 2,5 fois Sonnet ; accord 87 %.
- `python -I` ignore `PYTHONIOENCODING` : sous Windows, l'entrée des agents a été tronquée à 2 paires sur 66 sans erreur bloquante. Utiliser `python -I -X utf8`, et contrôler le nombre d'ids rendus contre le nombre envoyé (c'est ce contrôle qui l'a vu).
- Un compte annoncé de tête était faux (51 tags de concepts au lieu de 41) : le compte attendu écrit dans le script l'a arrêté. Mettre le chiffre annoncé à l'utilisateur dans un garde-fou du script.
- Chaque marche validée (périmètre, tags, atelier) a éloigné du tour pilote sans que l'IA le dise ; c'est l'utilisateur qui l'a vu. À chaque nouvelle marche, redire la distance au but de fond.
- Un micro but recopié mot pour mot peut contenir un chemin ou un dépôt privés : le garder en local (`.git/info/exclude`) plutôt que le modifier ; choix de l'utilisateur.

### Séance AF (2026-12-08) : système v2, vault et travaux
- Le vault, exclu en AE (rangé côté « tête »), contenait l'essentiel : 9 des 10 notions « absentes » de la vision étaient des tags du vault. Avant de fixer un périmètre, demander où l'utilisateur a rangé ses connaissances.
- Cadrage trop long avant le premier lancement (porte, contrôles, coût en plusieurs messages) : l'utilisateur a perdu patience. Quand le coût est déjà accepté, enchaîner porte + contrôles en un message, puis lancer.
- L'utilisateur lit des schémas, pas des paragraphes (« explique sans mots ») : résultat en grille de symboles d'abord, détail dans un fichier.
- Lancer en parallèle (4 agents à la fois, sorties écrites par Python avec chemins absolus) n'a perdu aucune sortie : 33 agents, 0 échec de forme. Le problème de X venait du `&` du shell, pas du parallélisme.
- Le but réel (« renforcer ma vision ou montrer où je me suis trompé ») n'est apparu qu'en cours de séance ; la première chaîne ne cherchait que les renforts. Demander « renforcer, corriger, ou les deux ? » avant de lancer une comparaison.

### Séance AI (2026-12-09) : briser les barrières avant le tour 1
- Annoncé « lire 3 docs officielles », fait : des résumés de recherche, sans le dire avant que l'utilisateur demande « qu'as-tu appris ? ». Dire tout de suite ce qui a été lu en entier, en résumé, ou pas du tout.
- Conclusion plus rapide que les sources (« une seule pièce à construire ») : la lecture montrait que Google fait relire chaque exclusion par un humain, donc au moins 4 pièces. Avant une conclusion, repasser chaque source et demander ce qu'elle change.
- L'utilisateur a dit « on fait ce que tu as dit » ; Claude a préparé une séance suivante au lieu de faire le travail. Quand le plan est validé, l'exécuter dans la séance en cours.
- `/repo-audit` répond à « adopter cet outil ? », pas à « comment l'outil traite tel cas ? ». Pour la seconde question : clone superficiel + recherche dans le code, avec fichier et ligne.
- Sur un projet test du système, l'utilisateur ne veut pas apprendre le domaine : Claude tranche les questions de domaine sur sources, et ne pose que des questions sur le système.

### Séance AJ (2026-12-09) : tour 1, partie A (étapes 1 à 8)
- Les étapes humaines du SaaS (5 trancher, 8 mesure) ont été remplies par Claude puis validées par l'utilisateur : le bouton 5 (« provenance = humain ») contredit la consigne « Claude tranche le domaine ». L'utilisateur : « les fuites viennent de moi […] je ne tranche pas sur "la chair" ».
- La règle « aucun mot sans décision, rien de perdu » (étape 6) produit une concaténation : v1 de 260 mots, fidèle et illisible.
- Le bouton 7 (« résidu ≤ tour précédent ») compare les termes de v0 à ceux de v1 : 0 → 36, il ne peut passer que par « non tranché ». Critère à redéfinir sur le même objet.
- Oubli vu par l'utilisateur : l'étape 8 fixe un seuil sans test de mesure ni table qui garde chaque mesure (borner et tracer). Séparer les tests mécaniques (oui/non) et les tests de mesure (alimentent une base).
- On ne prouve pas l'absence d'oubli (Dijkstra : un test montre la présence d'un bug, jamais son absence) ; 2 juges indépendants permettent de l'estimer par capture-recapture (n1 × n2 / communs).
- Agents de l'étape 4 à 7 : 5 lancements, 0,41 $ ; entrée courte = 0,03 à 0,13 $ par agent. Coût annoncé 2 $ : 5 fois trop.
- 2 juges `-p` sur la conversation filtrée (55 000 caractères, 0,48 $) : 16 et 15 points, 9 communs, environ 5 oublis non vus (estimation). Ils ont vu ce que Claude n'avait pas vu : « étapes 1 à 8 franchies » annoncé avec 2 boutons en échec, étapes en échec mal citées (5 et 8 au lieu de 5 et 7), mesure sur le chapitre 1 pour un horizon « lu en entier », aucun commit, branche ni tag demandés par les étapes. Dire « franchi à la lettre » ou « contourné », jamais « franchi » seul.
- « En échec » a été compris comme « pas fait » par l'utilisateur. Distinguer *faite* (la sortie existe) et *franchie* (le bouton a dit oui). Au tour 1, continuer après un bouton en échec, en écrivant « contourné » : c'est ce que l'utilisateur veut faire apparaître.

### Séance AK (2026-12-09) : tour 1, partie B (étapes 9 et 10)
- La règle de méthode du tour (« bouton en échec → contourné ») annulait toutes les serrures : vu par 2 agents `-p` (0,08 $), pas par le script de mots communs. Un bouton d'étape peut être contourné, une serrure jamais.
- Un verrou posé à l'étape 10 ne garde pas le passé : V-lineage a refusé 5 sorties de la partie A. Rejouer chaque nouveau verrou sur l'état réel, pas seulement sur ses cas de test.
- « Commit sans ticket » (étape 10) contredit les commits des étapes 3 à 10, avant les tickets (étape 23) : une serrure doit accepter la référence d'étape tant que le ticket n'existe pas.
- Tester le test : 2 verrous cassés exprès dans une copie → le rejeu les a vus (bouton NON). À faire avant d'écrire « 20 sur 20 ».
- Mandat de l'utilisateur au tour : Claude tranche les décisions humaines lui-même (jamais un agent `-p`) et note chaque cas comme violation « humain → Claude (mandat) ».
- 2 juges de séance (0,47 $) : 8 et 9 points, 4 communs, environ 5 non vus. Vus par eux seuls : plafond fixé par Claude avant le mandat et égal au nombre de règles (l'alerte ne peut pas sonner) ; règles corrigées jamais relues par une séance neuve ; bouton 10 tenu en local mais CI jamais lancée. Après une correction, relancer la séance neuve sur les règles changées.

### Séance AL (2026-12-09) : tour 1, partie C (étapes 11 à 18)
- L'exécutant a simplifié la consigne sans le dire : « selon le gabarit doc-template-* » remplacé par une forme inventée, chaîne v1 jetée (0,50 $ + audit 0,56 $). Vu par l'utilisateur (« les references ont-elles été prises ? »), par aucun contrôle. Avant de produire, relire le « But » de chaque étape et lister les fichiers qu'il nomme.
- Le gabarit MRD (« tête de chaîne, sans ⮌ ») n'a aucune case pour les exigences produit de l'horizon : M4B, chapitres et retraits ne pouvaient pas descendre au PRD. Jointure horizon ↔ chaîne à définir dans l'ossature ; au tour 1, horizon branché en 2e parent du BRD et du PRD.
- Le script de linéage a dit « vert » sur une chaîne qui avait perdu la moitié de l'horizon ; les 2 juges l'ont vue. Il a vu en revanche 3 docs modifiés hors du SaaS à 16:54 et 16:57 (cause non établie ; l’hypothèse « éditeur, fins de ligne » était fausse : les fichiers étaient en CRLF dès leur écriture par Python). Squelette par script, chair par juges : les deux sont nécessaires.
- Le contrôle « un seul ? » passe sur des questions qui en cachent deux (juge neuf : 4 sur 4). Même leçon qu'en AK : un script de forme mesure un objet voisin.
- Un juge qui ignore un 2e parent signale ses apports comme « digressions » (environ 10 fausses alertes). Déclarer tous les parents d'un lien dans la grille.
- Échantillon de l'étape 18 : 1 lien faux sur 2 (une page recopie sa parente) non vu par les juges : la nilpotence visée par les gabarits n'est contrôlée par personne.
- L'utilisateur trouve les docs « illisibles, dans le sens humain du terme » : la présentation des docs pour un humain est un sujet à part.
- Coût : 3,13 $ pour environ 1,05 $ annoncés (dont 2,08 $ pour refaire la chaîne et l'audit avec les gabarits). Une sortie d'agent non gardée avant le parsing JSON a coûté un relancement : écrire la sortie brute avant de la lire.

### Séance AM (2026-12-10) : corrections de l'étape 18 appliquées
- Appliquer une décision prise par une règle mécanique (étape 18) oblige à rejuger : 7 sur 18 ont changé (supprimer une section obligatoire pour une phrase fautive ; corriger les mots de l'utilisateur dans l'interview).
- Le script squelette a trouvé 2 fautes que verrous et linéage n'avaient pas vues (registre cassé, 4 décisions non nommées) ; un de ses contrôles était faux (fenêtre trop étroite) : vérifier chaque ✗ avant de corriger le doc.
- Un heredoc de Git Bash ajoute des lignes LF ; dans un registre CRLF scellé, le test du verrou réécrit le fichier en mode texte et casse le sceau (séance AM). Ajouter aux registres avec Python, en gardant les fins de ligne du fichier.
- Convergence : un 2e tour qui ne relit que les lignes changées coûte 5 fois moins (0,11 $ contre 0,55 $, 8 000 caractères contre 57 000) ; la règle « aucun défaut créé » l'a arrêté au 1er tour. Un défaut de structure (O-3) ne converge pas en reformulant.
- Coût annoncé à partir de la taille de l'entrée : 0,70 $ annoncés, 0,66 $ réels.

### Séance AN (2026-12-10) : tour 1, partie D (étapes 19 à 23)
- Alerte fausse : « le projet n'a pas de git », écrite depuis l'intérieur du dossier, alors que le dépôt parent le sauvegardait à chaque séance. Elle a créé une urgence inutile. Avant d'annoncer qu'une chose manque, regarder un niveau au-dessus.
- L'utilisateur ne suit plus quand les messages sont pleins de codes (PG, E-01, T-001, ✓) et ne disent pas où sont les fichiers : résumé en carrés de couleur et tableaux, en mots, une étape à la fois.
- La lecture du SRD par regex a manqué S-17 (« | » dans le texte) ; les tickets ont inventé des noms de commandes. C'est le script de couverture qui l'a vu ; les juges ont ensuite trouvé 13 autres exigences perdues. Le script voit qu'un élément est cité, pas qu'il est repris en entier.
- Un juge qui ne lit que le diff signale comme absentes des lignes hors du diff (3 alertes fausses sur 5). Lui donner le ticket entier, ou lui dire que le reste existe.
- Régénérer tous les tickets avant un tour de convergence fait gonfler le diff (125 lignes, 0,36 $ au lieu d'environ 0,10 $). Modifier seulement les lignes visées.
- Sous Windows, `core.autocrlf` change les octets, donc les empreintes du linéage : `.gitattributes` avec `* -text` dans le dépôt du projet.
- Le budget du but (10 $, somme du registre) compte le coût de la méthode : 5,57 $ dépensés avant le moindre code de l'outil.

### Séance AO (2026-12-10) : tour 1, partie D (étapes 24 à 27)
- Un dépôt peut être sain sur le disque et cassé sur GitHub : git gardait les fins de ligne Unix, les empreintes du linéage lisent le disque (Windows). Seul un clone neuf l'a montré. Vérifier sur un clone neuf avant d'annoncer « c'est sur GitHub ».
- Enchaîner des contrôles avec « ; » laisse passer un échec : le commit de l'étape 26 est parti sur un contrôle rouge. Utiliser « && ».
- Un contrôle d'une autre étape trouve ce que le contrôle dédié rate : S-17 manquait au linéage depuis l'étape 16, c'est le contrôle des tickets (24) qui l'a vu.
- Un cas piégé qui dépend d'un détail variable (le rang d'un ticket) casse dès que l'ordre change : piéger sur ce que la règle vise, pas sur un détail de l'exemple.
- Une décision a parfois une seule source, l'utilisateur (quel livre, où est le PDF) : le mandat ne peut pas la prendre.
- Avant d'accepter un fichier d'entrée, le confronter à l'horizon, pas seulement au SRD : la VO passait tous les contrôles techniques, mais l'horizon exige un livre déjà en français.
- Annonce de coût des agents : 1,10 $ annoncés, 1,35 $ réels (+23 %).

### Séance AP (2026-12-10) : tour 1, partie E (étapes 28 à 30)
- Un calcul qui lit un registre qui grandit (la dépense) ne se recalcule plus à l'identique : figer la valeur au moment de la décision et la recalculer à partir de cette valeur.
- Le script de découpe disait « couverture 100 % » alors que le branchement dans `outil/cli.py` manquait : il voit qu'un numéro de critère est cité, pas que le travail tient dans le périmètre. L'agent l'a vu dans ses « blocages » : demander les blocages à tout agent producteur.
- Des fichiers autorisés partagés entre tickets parents (`outil/cli.py`) rendent impossible la règle « périmètres disjoints » de l'étape 30 ; l'utilisateur accepte un partage déclaré et séquentiel, s'il est tracé.
- Une référence qui n'existe que dans l'entrée d'un agent (critères numérotés C1…) devient illisible dans sa sortie : le juge aveugle l'a vue. Les numéros doivent exister dans le fichier source, ou être expliqués dans la sortie.
- Encore un piège faible : supprimer un ticket redondant ne crée pas de trou. Piéger sur ce que la règle vise (un critère que plus personne ne couvre).
- Coût dit dans la conversation sans le calculer (0,93 $ annoncés, 0,69 $ réels) : sommer le registre avant d'écrire un coût.
- L'utilisateur lit mieux un brief en tableau ; mais un message de fin d'étape trop chargé (tableaux, codes, 3 demandes) l'a perdu : « je comprends rien ». Un schéma simple et une seule question ont suffi.

### Séance AQ (2026-12-10) : tour 1, partie F (étapes 31 à 33)
- Même erreur qu'en AM (lignes LF dans un registre CRLF scellé) : le finding existait, mais je n'avais pas relu `findings.md` avant de planifier. Relire les findings avant d'écrire dans un registre.
- Le budget d'un sprint fixé au planning, puis payé par les agents du planning lui-même, est vide avant le premier ticket (0,70 $ sur 0,72 $). Compter le coût du planning à part, ou fixer le budget après.
- Un élément que le plan donne comme existant (« pool de 52 rôles ») peut n'exister que hors du dépôt : demander à l'utilisateur où il est avant de contourner. Sa source a fait foi (54 rôles).
- Un piège qui modifie la donnée de la règle sans la mettre hors règle (un seul ticket en cours, renommé) ne piège rien : le piège doit créer la situation interdite (deux tickets en cours).
- L'utilisateur demande « c'est quoi » quand un message liste des règles en nombre (« 9 règles ») sans les dire : écrire les règles en clair, une ligne chacune.
- Séance AR : un agent `claude -p` sans `--permission-mode acceptEdits` ne peut rien écrire (refus silencieux, coût payé). Le contenu refusé reste lisible dans `permission_denials` du JSON de sortie.
- Séance AR : un contrôle peut lui-même créer une exigence (CO-1 « mot pour mot », SE-5 qui acceptait tout mot « consigne ») : relire chaque règle du script contre le contrat avant de la croire.
- Séance AR : une séance `claude -p` « isolée » reçoit quand même l'e-mail et le prénom du compte, l'état git avec les messages de commit, et la consigne de mémoire. La déclaration de contamination l'a montré ; dépôt public = retirer le prénom avant le commit.

### Séance AS (2026-12-11) : préparer une décomposition sur le laptop
- Le vault est hors git et hors Drive : en déplacement, tout ce qui en dépend est injoignable (décompositions, concepts, sources). Avant un départ, copier le vault sur un support privé accessible.
- Une décomposition contient les mots de la conversation : elle ne va jamais sur la branche d'un dépôt public, même provisoire. Travailler dans un dossier privé synchronisé, et ne commiter que contrat, bilan, findings, ledger.
- Un fichier vidé par couper-coller sur le Drive se retrouve par l'historique des versions (clic droit dans la liste des fichiers, « Gérer les versions »). Le connecteur Drive liste les versions mais ne les télécharge pas : c'est à l'utilisateur de le faire.
- Chemin d'un menu donné de mémoire, faux (la visionneuse n'a pas ce menu) : dire « de mémoire » et donner le chemin le plus sûr d'abord.
- « C'est bon » de l'utilisateur pris deux fois pour « le fichier est déposé » : vérifier le dossier avant de continuer, et ne poser que la question du fichier manquant.
