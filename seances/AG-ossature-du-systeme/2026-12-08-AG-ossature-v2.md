# Ossature du système, version 2 (séance AG, 2026-12-08)

Fusion de 5 ossatures : 4 producteurs vierges (2 Opus, 2 Sonnet) qui n'ont pas vu celle de l'IA, plus celle de l'IA (« ia »). Entrées des producteurs : horizon 2026-12-05, micro AG, système v2 (AF), Scrum Guide 2020. Légende : 🤖 agent (fuite possible) · ⚙️ script (déterministe) · 👤 humain.

## 0. Socle

### 1. Initialiser le dépôt et l'ossature — ⚙️ script

- **But** : Créer un dépôt identique pour chaque projet, avec ses dossiers, ses registres et la protection de main, avant toute écriture humaine ou IA.
- **Écran** : L'arborescence créée, le rôle de chaque dossier, et sous la carte le parcours complet des étapes avec l'étape courante en surbrillance
- **Bouton** (pour passer à la suite) : scripts/check_ossature retourne 0 : tous les dossiers et fichiers du gabarit existent et la protection de main est active
- **Sortie** : Dépôt git : horizon/, docs/{mrd,brd,prd,srd}/, backlog/, sprints/, tickets/, contrats/, juges/, roles/ (pool), protocole/, scripts/, tests/, registres/ (fuites.jsonl, appels-agent.jsonl en ajout seul), lineage/graph.yml vide, passation/, .claude/, .githooks/, ci/, etat.json, schéma des identifiants
- **Fuite** : aucune
- **Contrôle** (script) : Comparer l'arborescence au gabarit de référence et vérifier que main refuse un push direct — comparé à : Gabarit d'ossature versionné (scripts/schema_repo.json)
- **Repo** : git init ; main protégée (fusion par PR seulement, CI verte requise) ; commit « chore: ossature v1 »
- **Linéage** : Racine du graphe : lineage/graph.yml est créé vide. Tout fichier créé ensuite portera id, parent, empreinte du parent et provenance (humain ou IA), sinon le script de linéage le refuse.
- **Scrum** : aucun
- Notions : N07, N08, N09, N11, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

## A. Horizon

### 2. Écrire l'horizon en une phrase — 👤 humain

- **But** : Poser le but avec tes mots, avant tout contact avec l'IA (#but_pose).
- **Écran** : Un seul champ « Ton horizon en une phrase », sans suggestion ni autocomplétion IA, un compteur de phrases et le rappel : aucune IA n'a encore lu ce texte
- **Bouton** (pour passer à la suite) : Le script compte exactement 1 phrase non vide et le journal registres/appels-agent.jsonl ne contient aucun appel pour ce projet
- **Sortie** : horizon/brut.txt (une phrase)
- **Fuite** : La phrase ne dit pas tout ce que tu as en tête, contient plusieurs buts, ou est écrite sous l'influence d'une conversation IA récente.
- **Contrôle** (script) : Aucun appel au modèle sur cet écran (journal vide) ; nombre de phrases égal à 1 ; relecture de ta phrase avant de la figer — comparé à : Horodatage de horizon/brut.txt comparé à registres/appels-agent.jsonl
- **Repo** : main, horizon/brut.txt ; pas encore de commit (c'est l'étape 3 qui fige)
- **Linéage** : Racine de toute la chaîne : aucun parent. Le script vérifie que le champ parent est vide.
- **Scrum** : Product Owner : matière première du futur Product Goal
- Notions : N01, N07, N24 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 3. Figer la version zéro — ⚙️ script

- **But** : Figer la parole d'origine sans perte ni ajout, avec identifiant et empreinte, comme référence immuable (#version_zero).
- **Écran** : La phrase figée, son identifiant, sa date, son empreinte et la mention « immuable : toute nouvelle version sera un nouveau fichier daté »
- **Bouton** (pour passer à la suite) : Le commit existe, l'empreinte du fichier figé égale celle du texte saisi, et le hook d'immuabilité refuse une modification test de *-v0.md
- **Sortie** : horizon/AAAA-MM-JJ-v0.md (H-001@v0) avec front-matter : id, sha256, date, provenance=humain
- **Fuite** : aucune côté machine ; côté humain, la phrase peut rester floue, ce qui est voulu et traité aux étapes 4 à 7
- **Contrôle** (script) : Comparaison des empreintes ; hook pre-commit qui refuse toute modification d'une version figée ; empreinte recalculée à chaque CI — comparé à : horizon/brut.txt et empreinte SHA-256 enregistrée
- **Repo** : main, horizon/AAAA-MM-JJ-v0.md ; commit « horizon: H-001 v0 »
- **Linéage** : Nœud racine H-001@v0 du graphe ; tout enfant citera son identifiant et son empreinte comme parent_hash.
- **Scrum** : aucun
- Notions : N01, N07, N09, N11, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 4. Énumérer les sens de la phrase (matrice des sens) — 🤖 agent

- **But** : Éclater, préciser et nommer : rendre visible chaque mot ou tournure qui peut se lire de plusieurs façons, sans jamais choisir à ta place (#matrice_des_sens).
- **Écran** : La phrase avec les mots ambigus soulignés ; pour chacun, les lectures possibles en cases non pré-cochées, une case « autre » ; colonne « choix » grisée et réservée à toi
- **Bouton** (pour passer à la suite) : Deux séances neuves ont produit leur matrice, le script les a fusionnées, chaque terme a au moins deux lectures ou la mention « univoque », aucun choix n'est pré-rempli et chaque terme est une sous-chaîne exacte de H-001@v0
- **Sortie** : horizon/matrice-sens.yml (terme → lectures → incompatibilités, champ « choix » vide)
- **Fuite** : Ambiguïté oubliée ; sens tirés du dictionnaire ou de l'IA au lieu des tiens (#idiolecte) ; lecture favorisée par sa formulation ou son ordre ; complaisance (propriété 10) ; accrochage à la première idée (propriété 5).
- **Contrôle** (script) : Deux séances neuves indépendantes ; le script calcule l'union et la différence, signale les sens trouvés par une seule séance, mélange l'ordre des lectures et rejette tout champ de recommandation. Le rapprochement des doublons reste à ta charge. — comparé à : Matrice de la séance A comparée à celle de la séance B (propriété 20) et mots exacts de H-001@v0
- **Repo** : branche horizon/H-001 ; horizon/matrice-sens.yml ; commit « horizon: matrice H-001 »
- **Linéage** : Chaque entrée cite la position du mot dans H-001@v0 et porte parent_hash = empreinte de la v0 ; le script vérifie la citation et l'égalité.
- **Scrum** : aucun
- Notions : N02, N03, N08, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 5. Définir et trancher les sens — 👤 humain

- **But** : Toi seul choisis ce que tes mots veulent dire, selon ton propre vocabulaire ; on s'arrête quand le résidu d'ambiguïté ne baisse plus.
- **Écran** : Une question à la fois, avec les choix, « autre » et « je ne sais pas encore » ; pour chaque définition retenue, un exemple et un contre-exemple à confirmer ; compteur de résidu par tour
- **Bouton** (pour passer à la suite) : Chaque terme est tranché ou inscrit « non tranché » avec raison dans la liste visible ; chaque choix porte provenance=humain ; résidu = 0 ou identique sur deux tours consécutifs (#residu_ambiguite)
- **Sortie** : horizon/decisions-sens.md, glossaire.md, horizon/residus.md (liste visible de ce qui reste à trancher)
- **Fuite** : Choix par fatigue (« on s'en fout ») ; acceptation de la proposition de l'IA sans la lire (propriété 22) ; vocabulaire de l'IA qui remplace le tien.
- **Contrôle** (humain) : Le script vérifie qu'aucune ligne n'est sans décision et que chaque choix porte provenance=humain ; tu confirmes exemple et contre-exemple de chaque définition — comparé à : Ton usage réel du mot et matrice-sens.yml
- **Repo** : branche horizon/H-001 ; horizon/decisions-sens.md, glossaire.md, residus.md ; commit
- **Linéage** : Chaque définition pointe vers sa ligne de matrice et porte sa provenance (#provenance_des_choix).
- **Scrum** : Product Owner
- Notions : N02, N07, N08, N10 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 6. Produire la phrase claire — 🤖 agent

- **But** : Exécuter : réécrire l'horizon à partir de tes choix, sans rien perdre ni ajouter.
- **Écran** : v0 et v1 côte à côte ; chaque mot ajouté ou retiré est coloré et relié à une décision
- **Bouton** (pour passer à la suite) : Aucun mot ajouté sans décision liée (vérifié par script) et tu cliques « c'est bien ce que je veux dire »
- **Sortie** : horizon/AAAA-MM-JJ-v1.md (H-001@v1, phrase claire et table des choix)
- **Fuite** : Ajout d'une idée de l'IA ; disparition d'une réserve ou d'une condition ; mots changés en douce entre v0 et v1.
- **Contrôle** (humain) : Écart mot à mot calculé par script : tout mot nouveau doit pointer vers un choix, sinon il est signalé comme parent inventé ; puis ta validation ligne par ligne — comparé à : H-001@v0 et decisions-sens.md
- **Repo** : horizon/ ; nouveau fichier daté, la v0 reste intacte ; commit « horizon: H-001 v1 claire »
- **Linéage** : v1 cite v0 et les décisions avec leurs empreintes ; le script prouve le lien, toi seul juges sa justesse.
- **Scrum** : Product Owner
- Notions : N02, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 7. Juger la phrase claire à l'aveugle — 🤖 agent

- **But** : Vérifier par des regards neufs qu'il ne reste pas d'ambiguïté cachée et que la v1 couvre bien la v0.
- **Écran** : Les ambiguïtés restantes trouvées par chaque juge, le résidu comparé au tour précédent, et les morceaux de v0 non couverts par v1
- **Bouton** (pour passer à la suite) : Résidu inférieur ou égal au tour précédent, couverture complète, et chaque ambiguïté nouvelle est renvoyée à l'étape 5 ou marquée « non tranché » avec raison
- **Sortie** : horizon/jugement-v1.md (ambiguïtés restantes, couverture v0 → v1)
- **Fuite** : Juges du même modèle que l'auteur : erreurs corrélées, fausses alertes, oublis.
- **Contrôle** (juge) : Deux juges aveugles (#audit_aveugle) avec grille oui/non ; le script compare leurs listes et le résidu historisé — comparé à : H-001@v0 et résidu du tour précédent
- **Repo** : horizon/jugement-v1.md ; commit ; fusion de la branche horizon/H-001 dans main
- **Linéage** : Le jugement cite les empreintes de v0 et v1 ; si l'une change, il devient périmé.
- **Scrum** : Inspection
- Notions : N02, N08, N10 · Sources : prod-opus-2, ia

### 8. Fixer métrique, critère d'arrêt réfutable, délai et budget — 👤 humain

- **But** : Savoir comment juger que tu avances, quand arrêter et combien dépenser ; un objectif sans métrique est invalide (#arret_refutable).
- **Écran** : Formulaire fermé à champs obligatoires, un exemple de critère réfutable à côté, et la question « un résultat réel peut-il rendre ce critère faux ? »
- **Bouton** (pour passer à la suite) : Tous les champs sont remplis avec un nombre et une date future là où il en faut, « oui, il peut échouer » est coché, et le commit est antérieur à toute mesure
- **Sortie** : horizon/contrat-horizon.md : métrique, seuil, méthode de mesure, date de mesure, critère d'arrêt daté, délai, budget en $
- **Fuite** : Métrique qui porte sur un objet voisin de la vraie question (#ecart_question_mesure) ; critère infalsifiable ; seuil déplacé après avoir vu le résultat.
- **Contrôle** (script) : Le script valide le schéma, la date et l'antériorité du commit, et refuse tout changement de seuil sans nouvelle version datée. La pertinence de la métrique reste ton jugement. — comparé à : Gabarit de contrat d'horizon et première version commitée
- **Repo** : horizon/contrat-horizon.md ; commit « horizon: métrique » ; tag horizon-v1
- **Linéage** : Relié à H-001@v1 par identifiant et empreinte ; la métrique sera héritée par le MRD (#success-metrics, pointeur « ⮌ hérite »), le Product Goal et les Reviews.
- **Scrum** : Product Owner : valeur visée ; préfigure le Product Goal
- Notions : N01, N02, N08, N20 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

## B. Protocole IA

### 9. Écrire le protocole IA : peu de règles, contrat-type, traducteur — 👤 humain

- **But** : Fixer qui décide, ce que l'agent peut toucher, comment il reçoit sa mission (contrat Meyer : préconditions, postconditions, invariants) et comment on le juge ; classer chaque règle en « verrou » ou « jugement humain ».
- **Écran** : Les règles en trois colonnes : toi, l'IA, la machine ; chaque règle « jamais » indique le verrou qui la tiendra ; à côté, le contrat-type (but, format, outils, limites, fichiers autorisés, sortie) ; alerte si plus de N règles écrites
- **Bouton** (pour passer à la suite) : Chaque règle est classée, aucune paire contradictoire n'est ouverte, le nombre de règles écrites ne dépasse pas ton plafond, et tu as approuvé le protocole
- **Sortie** : CLAUDE.md court, protocole/axiomes.md (R-xx classées verrou ou jugement), protocole/contrat-type.md, protocole/grille-type.md, docs/protocole.md
- **Fuite** : Trop de consignes donc ignorées (propriété 6) ; consignes contradictoires (propriété 7) ; règle écrite prise pour un verrou ; règles perdues après résumé automatique (propriété 21).
- **Contrôle** (humain) : Le script compte les règles et liste les paires suspectes ; une séance neuve cherche les contradictions ; tu tranches — comparé à : Tes règles d'origine et la liste des défauts connus de l'humain et de l'IA
- **Repo** : branche protocole/v1 → PR vers main ; CLAUDE.md, protocole/, docs/protocole.md ; commit « protocole: v1 »
- **Linéage** : Chaque règle porte son origine (humain, IA, incident n°) ; le protocole et le contrat-type portent leur version et leur empreinte, que chaque contrat citera.
- **Scrum** : Scrum Master : établir les règles du travail
- Notions : N03, N06, N08, N10 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 10. Poser les verrous et prouver qu'ils bloquent — ⚙️ script

- **But** : Écrire « verrou » ne verrouille rien : chaque règle « jamais » devient un hook, un script ou une règle CI qui refuse un cas volontairement faux.
- **Écran** : La liste des verrous, chacun rouge sur son cas piégé (commit sans ticket, écriture hors périmètre, modification d'un fichier figé…) puis vert sur son cas sain
- **Bouton** (pour passer à la suite) : 100 % des verrous ont refusé leur cas piégé et accepté leur cas sain ; aucune règle « jamais » sans verrou
- **Sortie** : scripts/, .claude/settings.json et .claude/hooks/*, .githooks/, pipeline CI, tests/verrous/, registres/preuve-verrous.json
- **Fuite** : Un verrou ne couvre que la forme et les cas prévus ; un autre chemin peut le contourner.
- **Contrôle** (script) : Tests négatif et positif de chaque verrou, rejoués en CI à chaque modification de scripts/, .claude/ ou .githooks/ — comparé à : protocole/axiomes.md et cas piégés versionnés
- **Repo** : branche chore/verrous → PR ; scripts/, .claude/, .githooks/, ci/ ; commit « chore: verrous »
- **Linéage** : Chaque verrou porte en en-tête l'ID R-xx qu'il applique ; correspondance 1:1 vérifiée ; une règle « jamais » sans verrou fait échouer la CI.
- **Scrum** : Scrum Master ; fournit les vérificateurs de la future DoD
- Notions : N03, N06, N08, N09, N11 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

## C. Chaîne de doc

### 11. Interview de l'horizon — 🤖 agent

- **But** : Faire sortir de ta tête le contexte, les utilisateurs et les limites : 30 minutes, une question à la fois, mots gardés tels quels, puis restitution en contraintes fermées (#deux_planches).
- **Écran** : Une question, un champ de réponse, un minuteur de 30 min, un bouton « je ne sais pas » ; puis la liste des contraintes fermées à valider
- **Bouton** (pour passer à la suite) : Minuteur écoulé ou « rien à ajouter » cliqué, et chaque contrainte restituée est marquée oui, non ou à trancher
- **Sortie** : docs/interview.md (questions et réponses brutes, numérotées INT-n)
- **Fuite** : Questions qui soufflent la réponse (propriété 10) ; plusieurs questions d'un coup ; reformulation qui remplace tes mots ; besoin inventé ; sujet jamais abordé.
- **Contrôle** (humain) : Réponses enregistrées brutes par le SaaS (diff vide avec la saisie) ; un seul « ? » par message de l'agent ; un juge neuf répond « la question suggère-t-elle une réponse ? » ; tu rayes ce qui n'est pas ton besoin et ajoutes ce qui n'a pas été demandé — comparé à : Tes réponses brutes et H-001@v1
- **Repo** : branche docs/chaine ; docs/interview.md ; commit « docs: interview H-001 »
- **Linéage** : Chaque réponse INT-n est rattachée à H-001@v1 (empreinte vérifiée) et servira de parent aux besoins.
- **Scrum** : Product Owner : besoins des parties prenantes
- Notions : N04, N08, N10 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, ia

### 12. Rédiger le MRD — 🤖 agent

- **But** : Dire pour qui, pour quel problème et pour quelle valeur, selon le gabarit doc-template-MRD, avec la métrique héritée à l'identique.
- **Écran** : Les sections, chacune avec son pointeur « ⮌ hérite » et son statut de preuve (« sourcée » ou « supposée ») ; les phrases sans source en rouge
- **Bouton** (pour passer à la suite) : Lint du gabarit vert, aucune phrase sans source (ou « inconnu »), chaque supposition acceptée ou supprimée, #success-metrics identique au caractère près à la métrique de l'horizon
- **Sortie** : docs/MRD.md (M-001) avec section #success-metrics
- **Fuite** : Marché, besoin ou chiffre inventé pour remplir le gabarit ; réserve perdue (le chiffre est gardé, la condition est perdue, #reserve_perdue).
- **Contrôle** (script) : Le script compare métrique et seuil au caractère près et rejette tout paragraphe sans pointeur parent ; un juge aveugle répond ligne par ligne « chaque affirmation est-elle portée par la source ? » — comparé à : interview.md et contrat-horizon.md
- **Repo** : branche docs/mrd → PR vers main ; commit « docs: M-001 »
- **Linéage** : INT-n et H-001@v1 → MRD-n, via les ancres « ⮌ hérite » dont l'existence est vérifiée par script.
- **Scrum** : aucun
- Notions : N04, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 13. Rédiger le BRD (rupture R1) — 🤖 agent

- **But** : Passer du marché au besoin métier, avec le tool-template de R1 ; isoler et borner la part propre au métier (#epsilon_metier).
- **Écran** : Le BRD à côté du MRD, liens R1 surlignés, part métier encadrée
- **Bouton** (pour passer à la suite) : Chaque exigence de B-001 pointe vers M-001, chaque section de M-001 est reprise ou rejetée explicitement, métriques identiques au parent, juge aveugle à « oui »
- **Sortie** : docs/BRD.md (B-001), qui hérite de MRD#success-metrics
- **Fuite** : Rapprochement par le même mot plutôt que par la même fonction (#correspondance_fonctionnelle) ; part métier qui déborde sa borne ; invention d'un besoin.
- **Contrôle** (juge) : Le script calcule la couverture R1 dans les deux sens ; le juge aveugle répond « la fonction est-elle la même, pas seulement le mot ? » — comparé à : docs/MRD.md
- **Repo** : branche docs/brd → PR ; commit « docs: B-001 (R1) »
- **Linéage** : MRD-n → BRD-n ; règle des 100 % vérifiée par script. Le script prouve que le parent existe, pas que le lien est juste.
- **Scrum** : aucun
- Notions : N04, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 14. Rédiger le PRD (rupture R2) — 🤖 agent

- **But** : Décrire le quoi : les fonctionnalités F-xx de la V1, chacune avec un critère observable, et ce qui est hors V1.
- **Écran** : Les fonctionnalités avec leur exigence parente et leur statut de preuve, un bouton « ce n'est pas mon besoin » et une colonne « hors V1 »
- **Bouton** (pour passer à la suite) : Couverture bijective BRD ↔ F-xx, chaque F-xx a un parent et un critère observable, et tu as validé la liste et le hors V1
- **Sortie** : docs/PRD.md (P-001, features F-01…F-n, colonne « hors V1 »)
- **Fuite** : Gonflement du périmètre ; fonctionnalité digressive qui diverge de l'horizon ; exigence BRD perdue.
- **Contrôle** (juge) : Le script cherche les orphelins dans les deux sens ; un juge aveugle tranche feature par feature « sert-elle son parent ? » ; tu arbitres — comparé à : docs/BRD.md
- **Repo** : branche docs/prd → PR ; commit « docs: P-001 (R2) »
- **Linéage** : BRD-n → F-xx, avec empreinte du parent ; le script remonte F-xx → B → M → H-001.
- **Scrum** : Product Owner : décide du périmètre ; alimente le Product Backlog (le « quoi »)
- Notions : N04, N08, N21, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 15. Rédiger le SRD (rupture R3, le comment) — 🤖 agent

- **But** : Décomposer les comportements en implémentation : modules, jointures, préconditions, postconditions, invariants (Meyer), chaque choix nommant ses alternatives rejetées (#option_rejet_explicite).
- **Écran** : Un schéma des modules et de leurs jointures ; pour chaque choix, l'option retenue et les options écartées en langage simple
- **Bouton** (pour passer à la suite) : Chaque S-xx trace vers une F-xx, chaque choix a au moins une alternative rejetée motivée, chaque jointure a ses champs de contrat, lint du gabarit vert
- **Sortie** : docs/SRD.md (éléments S-xx avec option retenue et options rejetées)
- **Fuite** : Accrochage à la première architecture ; sur-ingénierie ; jointure PRD/SRD floue qui perd une contrainte (#jointure, lieu où naissent presque tous les défauts).
- **Contrôle** (juge) : Le script vérifie la trace S→F, le champ options_rejetees et les contrats de jointure ; un juge aveugle en séance neuve (rôle lead tech) répond à une grille oui/non sur les jointures et les contradictions — comparé à : docs/PRD.md
- **Repo** : branche docs/srd → PR ; commit « docs: S-001 (R3) »
- **Linéage** : F-xx → S-xx ; la rupture R4 (SRD→Code) sera vérifiée par les tickets et le trailer de commit.
- **Scrum** : Developers : le comment leur appartient ; le refinement prépare ce transfert
- Notions : N04, N06, N08, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 16. Vérifier le linéage structurel de la chaîne — ⚙️ script

- **But** : Prouver que les liens horizon → interview → MRD → BRD → PRD → SRD existent dans les deux sens, y compris à la jointure PRD↔SRD, avant de découper le travail.
- **Écran** : L'arbre de la chaîne : orphelins et ruptures en rouge, nœuds périmés (parent changé après eux) en orange
- **Bouton** (pour passer à la suite) : 0 identifiant manquant, 0 orphelin, 0 nœud périmé, 0 cycle ; chaque parent sans enfant est justifié
- **Sortie** : registres/lineage.json (graphe, orphelins, parents non couverts, nœuds périmés, cycles)
- **Fuite** : Un lien peut exister et être faux : le script prouve le squelette, pas la chair (#squelette_et_chair).
- **Contrôle** (script) : Existence, unicité, couverture et fraîcheur de chaque lien ; le script est lui-même testé avec un lien cassé exprès — comparé à : Empreintes actuelles des parents comparées aux parent_hash des enfants
- **Repo** : scripts/lineage.py lancé en CI ; registres/lineage.json généré, jamais édité à la main
- **Linéage** : C'est le registre central du linéage et son propre contrôle.
- **Scrum** : Transparence des artefacts
- Notions : N04, N08, N09, N23 · Sources : prod-sonnet-2, prod-sonnet-1, prod-opus-2, ia

### 17. Audit aveugle de la chaîne — 🤖 agent

- **But** : Chercher les liens faux, les digressions et les réserves perdues que le script ne voit pas.
- **Écran** : Les liens contestés : parent et enfant face à face, avec les passages cités
- **Bouton** (pour passer à la suite) : Chaque question de la grille a une réponse et une citation retrouvée mot pour mot ; déclaration de contamination remplie ; l'erreur plantée a été détectée
- **Sortie** : registres/audit-chaine.md (grille oui/non par lien, citations à l'appui, déclaration de contamination)
- **Fuite** : Juge du même modèle que le producteur : faux oui, faux non, mêmes angles morts.
- **Contrôle** (script) : Citations vérifiées mot pour mot ; une erreur plantée exprès (hors de la copie auditée) doit être trouvée, sinon le juge est noté défaillant au registre des fuites — comparé à : Documents sources et liste secrète des erreurs plantées
- **Repo** : registres/audit-chaine.md ; les erreurs plantées restent hors de la copie auditée
- **Linéage** : Chaque verdict cite les deux empreintes du lien jugé ; si l'une change, le verdict devient périmé.
- **Scrum** : Inspection
- Notions : N08, N10, N23 · Sources : prod-sonnet-2, prod-sonnet-1

### 18. Arbitrer et geler la chaîne — 👤 humain

- **But** : Décider pour chaque alerte : garder, corriger ou supprimer, et vérifier toi-même un échantillon de liens « oui ».
- **Écran** : Une alerte par page avec trois boutons (garder, corriger, supprimer), puis les liens tirés au sort avec « l'enfant sert-il vraiment le parent ? »
- **Bouton** (pour passer à la suite) : Zéro alerte sans décision ni raison, échantillon tiré au sort jugé, et le script de linéage repasse au vert
- **Sortie** : registres/decisions-chaine.md ; tag chaine-v1
- **Fuite** : Validation en série sans lecture.
- **Contrôle** (humain) : Décision et raison pour chaque alerte, relance de lineage.py ; les liens faux trouvés dans l'échantillon alimentent le taux de fuite — comparé à : Verdicts du juge sur l'échantillon
- **Repo** : fusion de docs/chaine dans main ; tag chaine-v1
- **Linéage** : Une correction en amont marque les descendants « à revoir ».
- **Scrum** : Product Owner ; Inspection
- Notions : N04, N08, N23 · Sources : prod-sonnet-2, prod-sonnet-1, prod-opus-2

## D. Product Backlog

### 19. Rôles Scrum et Product Goal — 👤 humain

- **But** : Attribuer les responsabilités du Scrum Guide 2020 (PO, Scrum Master, Developers) et formuler un seul Product Goal : un état futur du produit, avec métrique, échéance et budget.
- **Écran** : Carte des trois responsabilités avec leurs devoirs selon le guide (PO : Product Goal, items clairs, ordre, transparence) ; aide « À la date X, tel utilisateur peut faire Y, mesuré par Z » ; l'horizon affiché au-dessus
- **Bouton** (pour passer à la suite) : PO = une seule personne nommée ; exactement 1 Product Goal actif, avec métrique héritée, date, budget et lien vers H-001@v1
- **Sortie** : scrum/equipe.md, backlog/product-goal.md (PG-001 : état futur, métrique, échéance, budget $)
- **Fuite** : En solo, la fonction du PO se dilue ; Product Goal trop large, copie de l'horizon ou liste de fonctionnalités ; plusieurs objectifs ouverts.
- **Contrôle** (humain) : Le script vérifie l'unicité du PO et du PG actif, la métrique et le parent ; tu réponds oui ou non : « si ce but est atteint, l'horizon est-il plus proche ? » et « est-il atteignable puis abandonnable avant le suivant ? » — comparé à : H-001@v1, sa métrique, et les sections Product Owner et Product Goal du guide
- **Repo** : main ; scrum/equipe.md, backlog/product-goal.md ; commit « backlog: PG-001 »
- **Linéage** : H-001@v1 → PG-001 (hash vérifié) ; un statut « abandonné » doit être daté et motivé.
- **Scrum** : Product Owner (une personne, pas un comité), Scrum Master, Developers ; Product Goal, engagement du Product Backlog
- Notions : N12, N13, N15, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 20. Découper en epics — 🤖 agent

- **But** : Couvrir le Product Goal en epics : l'union des enfants couvre le parent, rien de plus, rien de moins (règle des 100 %).
- **Écran** : Arbre PG → epics → fonctionnalités, trous en rouge, ajouts en orange
- **Bouton** (pour passer à la suite) : Toute F-xx de la V1 est dans une epic, aucune epic sans parent, juge aveugle à « oui », et tu as validé « rien de plus »
- **Sortie** : backlog/epics/E-xx.md (parent, parent_hash, table de couverture)
- **Fuite** : Epic digressive (on diverge au lieu de converger) ; trou de couverture ; doublon.
- **Contrôle** (script) : Couverture et doublons par script (squelette) ; un juge aveugle répond « cette epic sert-elle le Product Goal ? » ; tu pèses la pertinence (chair) — comparé à : Liste des F-xx de la V1 et PG-001
- **Repo** : branche backlog/epics → PR ; commit « backlog: E-01..E-n »
- **Linéage** : PG-001 et F-xx → E-xx ; existence vérifiée par script, justesse par toi.
- **Scrum** : Product Backlog (refinement)
- Notions : N04, N21, N22, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 21. Écrire la Definition of Done — 👤 humain

- **But** : Décrire formellement l'état d'un Increment Done, en séparant la part prouvée par script de la part pesée par toi, en questions oui/non (#grille_oui_non).
- **Écran** : La DoD en deux colonnes « prouvé par script » et « pesé par toi » ; chaque ligne affiche son vérificateur nommé et le coût moyen de la DoD par ticket
- **Bouton** (pour passer à la suite) : Chaque ligne a un vérificateur existant qui s'exécute (0 ou 1) et a été prouvé sur un cas piégé ; la partie B est courte et fermée
- **Sortie** : backlog/DoD.md : partie A script (CI verte, tests, lint, linéage, trailer, périmètre, grille jugée, preuve attachée, passation) ; partie B humaine (utilisable, conforme à l'intention, essayée face au réel)
- **Fuite** : Ligne invérifiable ou sans vérificateur (déclarative) ; DoD baissée quand le temps manque ; DoD qui grossit jusqu'à coûter plus que le travail (#controle_devenu_projet).
- **Contrôle** (script) : Le script vérifie que chaque vérificateur cité existe et s'exécute ; toute modification passe par un commit dédié, avec décision datée, et est interdite pendant la production d'un ticket — comparé à : Dossier scripts/ et version de DoD active au Sprint Planning
- **Repo** : main ; backlog/DoD.md ; commit dédié « dod: v1 »
- **Linéage** : Chaque ligne de DoD → règle R-xx qu'elle protège ; chaque ticket Done cite le hash de la version de DoD appliquée.
- **Scrum** : Definition of Done, engagement de l'Increment ; les Developers sont tenus de la respecter
- Notions : N08, N09, N13, N17 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 22. Écrire la Definition of Ready et le gabarit de ticket — 👤 humain

- **But** : Fixer ce qu'un ticket doit contenir avant d'être pris : parent valide, valeur, critères oui/non, fichiers autorisés, hors périmètre, dépendances, taille d'un jour au plus, zéro question ouverte.
- **Écran** : Un exemple de ticket prêt et un de ticket non prêt, avec les champs obligatoires
- **Bouton** (pour passer à la suite) : Chaque règle de la DoR correspond à un champ du gabarit et à une vérification de scripts/dor.py
- **Sortie** : backlog/DoR.md et backlog/gabarit-ticket.md
- **Fuite** : DoR trop lourde (le contrôle devient le projet) ou champs remplis pour la forme. La DoR est une pratique courante, absente du Scrum Guide 2020.
- **Contrôle** (script) : Correspondance règle ↔ champ ↔ vérification — comparé à : gabarit-ticket.md et scripts/dor.py
- **Repo** : main ; backlog/DoR.md, backlog/gabarit-ticket.md ; commit « dor: v1 »
- **Linéage** : Chaque ticket enregistre la version de DoR appliquée.
- **Scrum** : Aide au refinement (pratique hors Scrum Guide)
- Notions : N16, N22 · Sources : prod-sonnet-2, prod-sonnet-1, prod-opus-2, ia

### 23. Rédiger les tickets, dont le premier — 🤖 agent

- **But** : Transformer chaque epic et ses éléments SRD en Product Backlog items petits, clairs et vérifiables, selon le gabarit fermé.
- **Écran** : Cartes de tickets modifiables, chacune avec son chemin jusqu'à l'horizon et sa grille oui/non
- **Bouton** (pour passer à la suite) : Tous les champs remplis, chaque critère se juge par oui ou non, l'union des tickets couvre l'epic, et tu as relu chaque ticket
- **Sortie** : backlog/tickets/T-xxx.md : « En tant que…, je veux…, afin de… », critères Étant donné / Quand / Alors en questions oui/non, hors périmètre, fichiers autorisés, dépendances, parents, alternatives rejetées, questions ouvertes, taille vide
- **Fuite** : Critère vague ; exigence technique perdue entre SRD et ticket ; périmètre inventé ; ticket trop gros ; scope ajouté hors epic ; parent inventé.
- **Contrôle** (juge) : Relecture par séance neuve avec grille : testable, un seul but, rien hors de l'epic, « ce critère se tranche-t-il en regardant le livrable ? » — comparé à : Epic parente, S-xx liés et DoR
- **Repo** : branche backlog/E-xx → PR ; backlog/tickets/
- **Linéage** : E-xx et S-xx → T-xxx avec empreintes (rupture R4) ; règle des 100 % sur l'epic.
- **Scrum** : Product Backlog items : le PO reste responsable de leur création claire même s'il délègue la rédaction
- Notions : N05, N10, N12, N15, N22, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 24. Contrôler la forme des tickets — ⚙️ script

- **But** : Refuser tout ticket incomplet ou en conflit avant qu'il entre dans le backlog ordonné.
- **Écran** : Tickets en vert ou rouge, champ manquant surligné, chevauchements de périmètre signalés
- **Bouton** (pour passer à la suite) : Aucun ticket refusé dans la liste à ordonner
- **Sortie** : Statut « conforme » ou « refusé » avec raisons
- **Fuite** : Un champ rempli peut être creux.
- **Contrôle** (script) : Champs obligatoires, mots interdits (« rapide », « propre », « etc. »), critères en question fermée, périmètre en chemins concrets, chevauchements de périmètre entre tickets (propriété 16), parent existant, dépendances sans boucle, couverture SRD → tickets — comparé à : gabarit-ticket.md, DoR.md et lineage.json
- **Repo** : scripts/check_ticket.py ; lancé en CI sur backlog/*
- **Linéage** : Refuse tout ticket sans chemin complet vers H-001.
- **Scrum** : Refinement
- Notions : N09, N16, N22, N23 · Sources : prod-opus-1, prod-sonnet-1, prod-opus-2

### 25. Prioriser le Product Backlog — 👤 humain

- **But** : Le PO ordonne les tickets par valeur, réduction de risque, dépendances et délai de retour réel ; l'agent peut proposer, le PO décide.
- **Écran** : Liste à glisser-déposer ; pour chaque ticket : valeur (1 à 5), réduction de risque (1 à 5), taille, score indicatif (valeur + risque) / taille, chaîne jusqu'à l'horizon ; ordre proposé par l'agent et ordre choisi côte à côte
- **Bouton** (pour passer à la suite) : Ordre total sans ex æquo, dépendances respectées, raison écrite pour les premiers rangs et tout écart au score, provenance=humain sur l'ordre final
- **Sortie** : backlog/ordre.md (rang, id, raison, dépendances, provenance de l'ordre)
- **Fuite** : Priorité à l'envie du moment ou au plus récent ; ordre de l'IA accepté sans lecture (propriété 22) ou complaisant (propriété 10) ; dérive loin du Product Goal.
- **Contrôle** (humain) : Le script signale dépendances inversées et écarts au score, et affiche le taux d'identité entre ordre proposé et choisi (identité totale = relecture) ; toi, PO, tu tranches — comparé à : PG-001
- **Repo** : main ; backlog/ordre.md ; un commit par réordonnancement, avec raison
- **Linéage** : Chaque rang → T-xxx → E-xx → PG-001 ; un ticket sans chaîne ne peut pas être classé ; l'historique git montre qui a changé l'ordre et pourquoi.
- **Scrum** : Product Owner (une seule personne) : ordonnancement et transparence du Product Backlog
- Notions : N12, N13, N15, N21 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 26. Affiner et dimensionner (réunion simulée) — 🤖 agent

- **But** : Lever les doutes, découper ce qui est trop gros et estimer la taille avec les rôles qui feront le travail.
- **Écran** : Réunion simulée : questions des rôles Developers au PO, tes réponses de PO, taille proposée, alerte si plus d'une journée, différence de chaque critère modifié
- **Bouton** (pour passer à la suite) : Plus de question bloquante, aucun ticket choisi ne dépasse une journée, et tu confirmes les tailles
- **Sortie** : Tickets enrichis : taille (1, 2, 3, 5), risques, découpages, questions résolues
- **Fuite** : Rôles joués par un seul modèle (accord artificiel) ; estimation instable, optimiste ou alignée sur ton attente ; scope modifié pendant la discussion.
- **Contrôle** (script) : Trois estimations en séances neuves sans voir ton avis ; en cas d'écart, découper ou clarifier ; taille réelle comparée à l'estimation en fin de sprint — comparé à : Les trois estimations, le ticket avant refinement et les tailles des tickets finis
- **Repo** : branche backlog/refinement → PR ; commit « refine T-xxx »
- **Linéage** : Un ticket découpé garde l'identifiant de son parent ; l'union des enfants doit couvrir ses critères.
- **Scrum** : Product Backlog refinement (activité continue) ; les Developers dimensionnent, le PO éclaire les arbitrages
- Notions : N10, N14, N15, N19, N22 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 27. Porte Definition of Ready — ⚙️ script

- **But** : Empêcher qu'un ticket flou entre dans un sprint : pas de go sans DoR.
- **Écran** : Checklist DoR par ticket (« porte des oui ») : valeur écrite, critères oui/non, parents à jour, taille ≤ 1 jour, dépendances levées, fichiers autorisés, résidu d'ambiguïté = 0 ; chaque case verte ou rouge
- **Bouton** (pour passer à la suite) : Assez de tickets ready en tête de backlog pour couvrir la capacité du prochain sprint
- **Sortie** : Statut « ready » ou « candidat » avec motifs
- **Fuite** : Le script vérifie que les champs existent, pas qu'ils sont justes ; ni la justesse de la taille.
- **Contrôle** (script) : scripts/dor.py évalue chaque ligne ; hook pre-commit : statut ready interdit sans DoR verte — comparé à : backlog/DoR.md
- **Repo** : scripts/dor.py ; CI sur backlog/* ; commit « backlog: ready »
- **Linéage** : Refuse tout ticket dont un parent est absent ou périmé : le linéage est un critère de ready.
- **Scrum** : DoR : pratique courante, absente du Scrum Guide 2020 ; traduit « prêt pour la sélection »
- Notions : N08, N09, N16 · Sources : prod-sonnet-2, prod-opus-1, prod-opus-2, ia

## E. Sprint

### 28. Calculer capacité, vélocité et budget — ⚙️ script

- **But** : Prévoir ce qui tient dans un sprint d'une semaine à partir de ce qui s'est réellement passé, et projeter temps et dollars jusqu'au Product Goal.
- **Écran** : Points Done par sprint, moyenne, heures et dollars disponibles, coût projeté jusqu'à PG-001 ; au sprint 1 : « vélocité inconnue, prévision = hypothèse »
- **Bouton** (pour passer à la suite) : Capacité déclarée ; au sprint 1, une petite charge d'essai (3 petits tickets au plus) est choisie
- **Sortie** : sprints/S-nn/capacite.json et registres/velocite.jsonl (moyenne des 3 derniers sprints, coût $ par point)
- **Fuite** : La vélocité n'est pas une promesse ; petit échantillon et heures déclarées à la main ; tailles gonflées ; réserve perdue si on oublie que seuls les items Done comptent.
- **Contrôle** (script) : Recalcul en CI ; seuls les tickets conformes à la DoD comptent, aucun demi-point ; un ticket non Done compté fait échouer le build — comparé à : Registre des tickets Done et fusionnés
- **Repo** : scripts/velocite.py ; sprints/S-nn/
- **Linéage** : Chaque point compté pointe vers un ticket Done et son commit de fusion.
- **Scrum** : Sprint Planning, sujet 2 (performance passée, capacité, DoD) ; vélocité : pratique hors Scrum Guide 2020
- Notions : N09, N19, N20 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 29. Sprint Planning : pourquoi et quoi — 👤 humain

- **But** : Sujet 1 : le PO propose la valeur et l'équipe fixe un Sprint Goal unique. Sujet 2 : sélectionner des tickets ready dans la capacité. Fixer dates et budget du sprint d'une semaine.
- **Écran** : Le Sprint Goal en une phrase et son lien à PG-001, la jauge « tailles sélectionnées / capacité », la liste des tickets ready ; timebox de 1 h pour une semaine
- **Bouton** (pour passer à la suite) : Un seul Sprint Goal relié à PG-001, uniquement des tickets ready, somme des tailles ≤ capacité, dates et budget fixés, SG figé avant la fin du planning
- **Sortie** : sprints/S-nn/sprint-backlog.md (SG-nn, tickets sélectionnés, dates, budget)
- **Fuite** : Sprint Goal qui n'est qu'une liste de tickets ; surcharge ; ticket sans rapport avec le Goal ; vélocité du sprint 1 inventée.
- **Contrôle** (humain) : Le script vérifie unicité du SG, lien, statut ready et capacité ; tu confirmes que SG-nn dit pourquoi le sprint a de la valeur et reste vrai même si un ticket change — comparé à : PG-001, capacite.json et DoR.md
- **Repo** : branche sprint/S-nn ; sprints/S-nn/ ; tag S-nn-debut
- **Linéage** : PG-001 → SG-nn → tickets sélectionnés.
- **Scrum** : Sprint Planning (sujets 1 et 2) ; Sprint Goal ; Sprint d'une semaine ; PO et Developers
- Notions : N13, N14, N15, N18, N20 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 30. Sprint Planning : comment, découpe en tickets du jour — 🤖 agent

- **But** : Sujet 3 : les Developers découpent chaque ticket sélectionné en micro-buts d'une journée ou moins, à périmètres de fichiers disjoints.
- **Écran** : Pour chaque ticket sélectionné, ses tickets du jour, leur périmètre et la vérification de couverture
- **Bouton** (pour passer à la suite) : L'union des tickets du jour couvre chaque ticket parent (règle des 100 %), chacun ≤ 1 jour, périmètres disjoints, tu as lu le plan
- **Sortie** : Plan du Sprint Backlog : tickets/T-xxx.md du jour (parent, critères oui/non, périmètre, ordre)
- **Fuite** : Ticket du jour hors parent ; trou de couverture ; deux tickets sur les mêmes fichiers (propriété 16) ; plan de l'IA accepté sans lecture.
- **Contrôle** (script) : Le script vérifie couverture, disjonction des périmètres et parent ; un juge aveugle répond « ce ticket est-il jugeable le jour même ? » — comparé à : Tickets parents sélectionnés
- **Repo** : branche sprint/S-nn ; tickets/ ; commit « sprint: S-nn tickets du jour »
- **Linéage** : T-jour → T-xxx → E-xx → F-xx → PG-001 → H-001, vérifié de bout en bout.
- **Scrum** : Sprint Planning (sujet 3) ; Sprint Backlog, plan appartenant aux Developers
- Notions : N12, N20, N22, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

## F. Ticket du jour

### 31. Daily Scrum en duo — ⚙️ script

- **But** : En 15 minutes, inspecter l'avancée vers le Sprint Goal, nommer les obstacles et choisir le ticket du jour.
- **Écran** : Sprint Goal, fait, restant, bloqué, fuites ouvertes, budget consommé, ticket proposé (le plus haut non bloqué) ; une question : « qu'est-ce qui menace le Sprint Goal ? » ; chronomètre 15 min
- **Bouton** (pour passer à la suite) : Ta réponse sur les obstacles est saisie (même « rien »), chaque blocage a une action, un ticket du jour est retenu dans le Sprint Backlog ; un choix hors ordre exige une raison écrite
- **Sortie** : sprints/S-nn/daily/AAAA-MM-JJ.md (ticket proposé, obstacles et action, plan du jour)
- **Fuite** : L'état des fichiers ne dit pas les obstacles qui sont dans ta tête ; un travail non commité n'apparaît pas ; tableau consulté sans décision ; passation ignorée.
- **Contrôle** (script) : État calculé depuis git et la CI, jamais depuis un récit d'agent ; champ obstacles obligatoire ; ticket hors Sprint Backlog refusé — comparé à : sprint-backlog.md et ordre des tickets
- **Repo** : scripts/daily.py ; branche sprint/S-nn ; sprints/S-nn/daily/
- **Linéage** : Daily → T-xxx → SG-nn ; chaque ligne d'état vient d'un commit ou d'un ticket.
- **Scrum** : Daily Scrum (événement des Developers ; PO et SM y sont à ce titre s'ils produisent), adapté au duo
- Notions : N09, N12, N14, N18 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 32. Donner le go du ticket du jour — 👤 humain

- **But** : Confirmer qu'un seul ticket est en cours, qu'il est toujours prêt et que son fil jusqu'à l'horizon est intact.
- **Écran** : Le ticket, son fil jusqu'à l'horizon en une ligne par niveau, la DoR rejouée, le budget maximal de la séance, le bouton « Go »
- **Bouton** (pour passer à la suite) : DoR verte au moment du clic, linéage ticket → epic → horizon frais, dépendances terminées, aucun autre ticket en cours sur ce périmètre, go signé
- **Sortie** : Ticket « en cours » dans etat.json, avec les empreintes du ticket et de ses parents
- **Fuite** : Go machinal sur un ticket devenu faux.
- **Contrôle** (script) : DoR et fraîcheur du linéage rejouées automatiquement ; sans vert, le bouton reste gris — comparé à : DoR.md et registres/lineage.json
- **Repo** : etat.json ; commit « go: T-xxx »
- **Linéage** : Le go enregistre les empreintes du ticket et de ses parents (#provenance_des_choix).
- **Scrum** : Sprint Backlog ; pas de go sans DoR
- Notions : N05, N07, N12, N16, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 33. Former l'équipe du jour — 🤖 agent

- **But** : Projeter le pool de 52 rôles en questions de risque et ne garder que ceux qui comptent pour ce ticket : un producteur, un juge, un auteur de script (#projection_du_pool).
- **Écran** : Les risques du ticket, la formation proposée (ex. producteur data eng, juge lead tech, script expert CI) avec la raison de chacun, et les rôles écartés avec leur raison
- **Bouton** (pour passer à la suite) : Rôles existants dans le pool, chacun lié à un risque, plafond d'effectif respecté, juge distinct du producteur et dans une autre séance, et tu as validé
- **Sortie** : contrats/T-xxx/equipe.yml (rôle → risque couvert → type producteur/juge/script, raison)
- **Fuite** : Choix variable d'un essai à l'autre ; équipe trop grande ; rôle décoratif qui donne une fausse confiance ; juge corrélé au producteur ; orchestrateur non tenu par un verrou (#orchestrateur_non_verrouille).
- **Contrôle** (humain) : Le script vérifie appartenance au pool, lien rôle → risque, plafond et séparation des séances ; tu pèses les rôles écartés — comparé à : Pool de rôles versionné et risques du ticket
- **Repo** : roles/ (pool) ; contrats/T-xxx/equipe.yml ; commit « équipe: T-xxx »
- **Linéage** : T-xxx → équipe, avec la version de chaque fiche de rôle.
- **Scrum** : Developers : auto-organisés, ils décident qui fait quoi
- Notions : N06, N10, N12 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

## G. Mise en œuvre Claude Code

### 34. Assembler les contrats des agents — ⚙️ script

- **But** : Donner à chaque agent une entrée unique et complète : but au début et rappelé à la fin, préconditions, postconditions, invariants, périmètre d'écriture, outils, limites, format et emplacement de sortie, grille oui/non, sans les raisons vécues (#justification_retenue).
- **Écran** : Le contrat tel qu'il sera envoyé, chaque champ relié à sa source, et sa différence avec le ticket
- **Bouton** (pour passer à la suite) : Tous les champs présents depuis leurs sources, aucun renvoi implicite, périmètre identique au ticket, critères recopiés mot pour mot, but en tête et en fin, aucune section « raisons », et tu as lu le contrat
- **Sortie** : contrats/T-xxx/producteur.md et juge.md
- **Fuite** : Un extrait mal choisi par ses liens prive l'agent d'une information ; traduction humain → machine infidèle.
- **Contrôle** (script) : Validation du schéma, résolution de chaque référence, position de la consigne clé (propriété 1) — comparé à : Gabarit de contrat, ticket et registre de linéage
- **Repo** : scripts/contrat.py ; contrats/T-xxx/ commité
- **Linéage** : Le contrat porte les empreintes du ticket, du SRD, de la DoD, du protocole et du contrat-type : ticket modifié = contrat périmé.
- **Scrum** : Plan du Sprint Backlog (le comment)
- Notions : N03, N06, N09, N22, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 35. Ouvrir une séance isolée et déclarer la contamination — ⚙️ script

- **But** : Un ticket, une branche, un worktree, une séance neuve ; contrat envoyé en un seul message ; l'agent observe avant d'agir et déclare ce qu'il sait déjà de toi et d'où.
- **Écran** : La commande lancée, le dossier, la branche, l'identifiant de séance et la déclaration de contamination
- **Bouton** (pour passer à la suite) : Branche propre issue de main à jour, hooks actifs, identifiant de séance jamais vu, observation écrite avant toute écriture, déclaration sans source non prévue
- **Sortie** : Branche ticket/T-xxx, worktree, séance Claude Code neuve (claude -p), tickets/T-xxx/contamination.md, tickets/T-xxx/observation.txt (pwd, git status, branche)
- **Fuite** : Contamination par la mémoire, un CLAUDE.md global ou des fichiers voisins ; modification avant observation (propriété 18) ; contrat donné en morceaux (propriété 4) ; déclaration incomplète.
- **Contrôle** (script) : Hook SessionStart injecte le contrat ; hook PreToolUse bloque toute écriture tant que l'observation et la déclaration manquent ; inventaire par script des fichiers de contexte et de mémoire chargés — comparé à : Liste des sources autorisées par le contrat
- **Repo** : git worktree ; git switch -c ticket/T-xxx depuis main ; dossier de travail = périmètre du contrat
- **Linéage** : Branche nommée par le T-id ; le hook refuse une branche ticket/* sans ticket du Sprint Backlog ; identifiant de séance enregistré avec l'empreinte du contrat.
- **Scrum** : Sprint (exécution) ; Developers
- Notions : N03, N06, N10, N11 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 36. Écrire les contrôles avant le code — 🤖 agent

- **But** : Transformer chaque critère d'acceptation en test ou point de grille qui échoue tant que rien n'est fait, et écrire controles.md (forme et sens, cascade script → juge → humain).
- **Écran** : Tableau critère → test → résultat rouge, chaque test expliqué en français
- **Bouton** (pour passer à la suite) : Chaque critère a un test ou un point humain, chaque test échoue pour la bonne raison, et tu as validé
- **Sortie** : tests/T-xxx/, contrats/T-xxx/controles.md (critère → test ou point humain → type de contrôle)
- **Fuite** : Test creux ou toujours vert ; critère mal traduit ; test qui vérifie autre chose que le critère.
- **Contrôle** (script) : Échec initial constaté en CI ; correspondance critère par test vérifiée ; tu relis le sens — comparé à : Critères du ticket
- **Repo** : tests/ ; commit séparé « test(T-xxx): … »
- **Linéage** : Chaque test porte l'identifiant du critère T-xxx/CA-m.
- **Scrum** : Developers : qualité ; Definition of Done
- Notions : N06, N08, N17 · Sources : prod-sonnet-2, prod-sonnet-1, ia

### 37. Faire proposer et approuver le plan — 🤖 agent

- **But** : Comprendre ce qui va être modifié avant que cela le soit (mode plan, lecture seule).
- **Écran** : Un schéma, les fichiers à toucher, les étapes en langage débutant, les hypothèses
- **Bouton** (pour passer à la suite) : Fichiers du plan inclus dans le périmètre (script) et tu cliques « approuver » après avoir reformulé en une phrase ce qui va changer
- **Sortie** : contrats/T-xxx/plan.md
- **Fuite** : Accrochage à la première idée ; plan fondé sur une hypothèse non vérifiée ; approbation sans compréhension.
- **Contrôle** (humain) : Périmètre comparé par script ; ta reformulation — comparé à : Contrat et ticket
- **Repo** : worktree de ticket/T-xxx ; contrats/T-xxx/plan.md
- **Linéage** : Chaque étape du plan cite au moins un critère ; plan.md → empreinte du contrat.
- **Scrum** : Developers : plan du Sprint Backlog
- Notions : N03, N06, N10 · Sources : prod-sonnet-2, prod-sonnet-1

### 38. Produire sous contrat — 🤖 agent

- **But** : Le producteur réalise le ticket dans son périmètre et pense librement à l'intérieur de frontières mécanisées (#mecaniser_les_frontieres).
- **Écran** : Journal en direct : fichiers modifiés (rouges si hors périmètre), commits, tests, blocages des hooks, taille de séance et dépense
- **Bouton** (pour passer à la suite) : L'agent s'est arrêté avec un rapport et le hook Stop a trouvé les preuves exigées ; sa déclaration « fini » ne vaut pas validation
- **Sortie** : Code ou livrable, tickets/T-xxx/preuves/, journal des commandes, coût de la séance
- **Fuite** : Débordement de périmètre ; faux « terminé » (propriété 12) ; test affaibli ; qualité qui baisse en séance longue (propriétés 2 et 3) ; règles perdues après résumé automatique (propriété 21) ; longues commandes tapées en ligne (propriété 19).
- **Contrôle** (script) : Hooks : PreToolUse refuse l'écriture hors périmètre et dans les tests validés ; SessionStart compact réinjecte règles et contrat ; Stop refuse la fin sans preuve ; arrêt au plafond de budget ; commandes longues via scripts/ ; taille de séance affichée par le SaaS — comparé à : Contrat (périmètre, postconditions) et commit des tests
- **Repo** : branche ticket/T-xxx ; petits commits
- **Linéage** : Chaque preuve est nommée avec l'ID du critère qu'elle sert.
- **Scrum** : Developers : création de l'Increment
- Notions : N06, N08, N09, N10, N11 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 39. Commit et trailer de linéage (rupture R4) — ⚙️ script

- **But** : Relier chaque commit à son ticket et à l'élément SRD, et vérifier qu'il ne touche que le périmètre.
- **Écran** : Liste des commits, trailers, fichiers touchés comparés au périmètre
- **Bouton** (pour passer à la suite) : Hook commit-msg accepte (trailers présents, ticket en cours existant), pre-commit vert, fichiers modifiés ⊂ périmètre
- **Sortie** : Commits « type(T-xxx): … » avec trailers « Ticket: T-xxx » et « Lineage: S-xx »
- **Fuite** : Le trailer prouve l'existence du lien, pas que le code sert vraiment le ticket (chair, étapes 41 à 43) ; commit fourre-tout.
- **Contrôle** (script) : Hooks git commit-msg et pre-commit, puis même vérification rejouée en CI (on ne se fie pas au poste local) — comparé à : Périmètre du ticket
- **Repo** : branche ticket/T-xxx
- **Linéage** : Commit → T-xxx → S-xx → … → H-001 ; un commit sans trailer est un orphelin bloqué.
- **Scrum** : Increment (en construction)
- Notions : N09, N11, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

## H. Vérification

### 40. CI : le squelette et la DoD automatique — ⚙️ script

- **But** : Prouver par la machine, dans un environnement propre, tout ce qui peut l'être, sans faire confiance au récit de l'agent.
- **Écran** : Chaque ligne scriptée de la DoD en vert ou rouge, avec la sortie brute
- **Bouton** (pour passer à la suite) : Tout est vert ; sinon retour à l'étape 38, avec arrêt et redécoupage après 3 échecs
- **Sortie** : Rapport CI attaché à la PR et tickets/T-xxx/ci.json
- **Fuite** : Ce qui n'est pas testé passe ; un test faible laisse passer (mesuré à l'étape 42) ; un test instable peut changer de résultat.
- **Contrôle** (script) : Build, tests, lint des gabarits, périmètre, secrets, trailers, check_lineage de bout en bout, tests inchangés depuis leur validation ; instabilité enregistrée comme fuite — comparé à : DoD.md partie A, contrat et lineage.json
- **Repo** : CI sur la demande de fusion ; main protégée, fusion bloquée si rouge
- **Linéage** : Rapport rattaché au hash exact du commit testé ; check_lineage remonte chaque commit jusqu'à H-001 et vérifie les empreintes figées.
- **Scrum** : Definition of Done (partie mécanisable)
- Notions : N08, N09, N17, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 41. Audit aveugle du livrable : la chair — 🤖 agent

- **But** : Faire juger le livrable par une ou deux séances (idéalement deux modèles) qui ne voient ni la conversation ni les raisons du producteur.
- **Écran** : Grille critère par critère, réponse du juge et passage cité
- **Bouton** (pour passer à la suite) : Tous les oui obligatoires avec preuve, juge de séance différente du producteur ; sinon retour à l'étape 38 avec les écarts (deux retours au plus, puis retour au backlog)
- **Sortie** : juges/T-xxx.yml (oui/non par critère, preuve citée : fichier et ligne, degré d'altérité du juge)
- **Fuite** : Juge complaisant ou corrélé au producteur (même modèle, même angle mort) ; remarques inventées ; boucle sans fin de retouches.
- **Contrôle** (juge) : Le script refuse un oui sans citation réellement présente dans le diff ; le degré d'altérité est enregistré (#degres_alterite) ; le plafond de retours est compté — comparé à : Critères oui/non du contrat et fichiers du commit audité
- **Repo** : juges/T-xxx.yml sur la branche ticket/T-xxx
- **Linéage** : Verdict → hash du diff jugé : tout nouveau commit le périme ; le juge déclare son ID de séance.
- **Scrum** : Definition of Done (partie jugée)
- Notions : N08, N10, N17 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 42. Tirage au sort et taux de fuite — 👤 humain

- **But** : Mesurer ce que les juges ratent : des verdicts et des liens tirés au sort sont rejugés par toi.
- **Écran** : L'élément tiré, le verdict du juge, ta réponse oui/non, et le taux de fuite avec sa borne (0 erreur sur n laisse jusqu'à environ 3/n)
- **Bouton** (pour passer à la suite) : L'élément tiré est rejugé et l'écart éventuel enregistré
- **Sortie** : Lignes ajoutées à registres/fuites.jsonl (étape de naissance, étape de détection, contrôle qui a raté) ; taux de fuite mis à jour
- **Fuite** : Échantillon trop petit pour conclure ; ta propre fatigue au rejugement.
- **Contrôle** (humain) : Le script tire au hasard, compare ta réponse au verdict et calcule le taux avec la règle de trois (#taux_de_fuite) — comparé à : Verdict du juge sur l'échantillon
- **Repo** : registres/fuites.jsonl en ajout seul (le hook refuse toute modification ou suppression)
- **Linéage** : Chaque fuite cite l'étape et l'artefact où elle est née.
- **Scrum** : Inspection ; matière de la Sprint Retrospective
- Notions : N08, N10, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 43. Essayer et accepter (recette du PO) — 👤 humain

- **But** : Toi, tu essaies le résultat réel avant de l'intégrer : celui qui raconte le résultat n'est jamais celui qui l'accepte (#reel_delegue).
- **Écran** : Marche à suivre pas à pas, critères à cocher, diff résumé et complet, avertissement sur ce qui n'a pas été vérifié, boutons « Accepter » et « Renvoyer au backlog »
- **Bouton** (pour passer à la suite) : Chaque critère essayé avec une observation écrite, DoD A et B satisfaites, livrable réel ouvert (trace d'exécution) ; sinon le ticket retourne au backlog
- **Sortie** : Décision Done (partie B de la DoD cochée) ou retour au Product Backlog, avec raison
- **Fuite** : Acceptation sur parole, par fatigue (« ça ira »), ou sans vérifier (propriété 22).
- **Contrôle** (humain) : Bouton Accepter gris tant que le livrable réel n'a pas été ouvert ; saisie de ce que tu as observé par critère ; une revue anormalement courte est signalée au registre ; le script vérifie que l'acceptant n'est pas la séance productrice — comparé à : DoD.md partie B et critères du ticket
- **Repo** : approbation de la demande de fusion
- **Linéage** : La recette cite T-xxx, le commit et la version de DoD.
- **Scrum** : Increment ; le PO inspecte la valeur (acceptation : pratique courante, le guide exige la DoD)
- Notions : N07, N10, N15, N17 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 44. Fusionner et fermer le linéage — ⚙️ script

- **But** : Intégrer l'incrément dans main et vérifier la chaîne complète de l'horizon jusqu'au commit.
- **Écran** : Chemin cliquable H-001 → PG → E → T → CA → test → commit → fusion
- **Bouton** (pour passer à la suite) : CI verte sur le commit fusionné et chemin complet sans rupture
- **Sortie** : Fusion squash dans main (trailers conservés), ticket Done avec le SHA de fusion, ligne dans registres/velocite.jsonl, lineage.json à jour
- **Fuite** : Le chemin prouve l'existence des liens, pas que le code sert l'horizon.
- **Contrôle** (script) : Hook post-merge : commits sans ticket, ticket Done sans commit, parents périmés — comparé à : backlog/, git log, documents
- **Repo** : fusion squash dans main ; tag éventuel inc-S-nn-T-xxx ; suppression de la branche et du worktree après vérification
- **Linéage** : Bouclage complet H-001 → … → fusion → incrément, parcourable dans les deux sens.
- **Scrum** : Increment (né quand un item atteint la DoD)
- Notions : N09, N11, N17, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

## I. Clôture

### 45. Clore la séance et écrire la passation — ⚙️ script

- **But** : Laisser à la séance suivante, qui part de zéro (propriété 13), une passation générée depuis les artefacts et non le récit de l'agent.
- **Écran** : La passation, chaque affirmation avec son statut de preuve et son lien, et un lien tiré au sort à vérifier
- **Bouton** (pour passer à la suite) : Chaque affirmation pointe vers une preuve existante (#statut_de_preuve), rien de non commité, et tu as relu et complété les réserves
- **Sortie** : passation/AAAA-MM-JJ-T-xxx.md (fait, non fait, doutes, prochaine action, coût) avec champ « réserves et questions ouvertes »
- **Fuite** : Le champ libre humain peut perdre une réserve (#reserve_perdue) ; résumé qui garde le résultat et perd la condition (propriété 14).
- **Contrôle** (script) : Le script refuse toute ligne sans lien vérifiable (#recit_de_boucle) — comparé à : git log, CI et fichiers du ticket
- **Repo** : main ; passation/ ; commit « cloture: T-xxx »
- **Linéage** : Passation → T-xxx → SHA de fusion. Tant que le sprint a des tickets, retour à l'étape 31.
- **Scrum** : Transparence du Sprint Backlog ; prépare le Daily suivant
- Notions : N06, N07, N09, N12, N23 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

## J. Retour du réel

### 46. Sprint Review et retour du réel — 👤 humain

- **But** : Confronter l'incrément de la semaine au réel, au Sprint Goal, au Product Goal et à la métrique pré-enregistrée, puis adapter le backlog. Séance de travail, pas présentation.
- **Écran** : Sprint Goal atteint ou non, démonstration, métrique avant et après face au seuil, retours bruts avec source, budget et délai restants, ajustements à trancher
- **Bouton** (pour passer à la suite) : Au moins une observation réelle notée avec sa source (ou « aucun retour »), et une décision du PO sur le backlog (même « aucun changement »)
- **Sortie** : sprints/S-nn/review.md (atteint ou non, mesure réelle et source, ajustements), backlog/ordre.md mis à jour
- **Fuite** : Tu es juge et partie ; un compliment ou une démonstration remplace un usage réel ; mesure sur un objet voisin ; récit à la place du réel.
- **Contrôle** (humain) : Le script compare la mesure au seuil pré-enregistré sans recalcul a posteriori ; observation datée et sourcée, idéalement par une autre personne que toi — comparé à : contrat-horizon.md et PG-001
- **Repo** : sprints/S-nn/review.md ; PR vers main
- **Linéage** : Chaque retour devient un ticket qui cite sa source, ou une note « écarté » avec raison ; Review → SG → PG → H.
- **Scrum** : Sprint Review ; Product Owner et parties prenantes ; progrès vers le Product Goal
- Notions : N13, N14, N15, N18, N20, N21 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2

### 47. Rétrospective : transformer les fuites en mécanismes — 👤 humain

- **But** : Inspecter le processus, la DoD et les coûts ; toute fuite vue deux fois devient un verrou, un test ou une ligne de grille, pas une heuristique (#heuristique_vers_mecanisme).
- **Écran** : Fuites par étape de naissance et de détection, répétitions en rouge, taux de fuite, contrôles qui n'attrapent rien et leur coût, alerte si le coût des contrôles dépasse celui du travail
- **Bouton** (pour passer à la suite) : Une amélioration choisie ; chaque fuite vue deux fois a un mécanisme commité et testé ou une décision « acceptée, bornée » datée ; l'alerte « contrôle devenu projet » a été examinée
- **Sortie** : sprints/S-nn/retro.md, 1 à 3 actions (hooks, tests, lignes de grille), DoD et DoR versionnées, enrichissements validés du pool de rôles
- **Fuite** : Fuites non déclarées ; heuristique écrite au lieu d'un verrou ; règles empilées jusqu'à ce que le contrôle remplace le projet.
- **Contrôle** (script) : Le script compte les fuites récurrentes sans mécanisme (doit être 0, bloque la clôture du sprint sinon), limite les actions à 3 et compare le temps de contrôle au temps de production avec un seuil fixé d'avance (#arret_bon_marche) — comparé à : registres/fuites.jsonl et plafond de coût que tu as fixé
- **Repo** : branche retro/S-nn → PR ; un nouveau verrou repasse par l'étape 10
- **Linéage** : Chaque mécanisme cite les fuites qui le justifient et l'étape où elles sont nées.
- **Scrum** : Sprint Retrospective (clôt le sprint) ; Scrum Master ; inspection de la DoD
- Notions : N08, N09, N10, N14, N17, N19 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

### 48. Revenir à l'horizon et reboucler — 👤 humain

- **But** : Continuer, réviser l'horizon ou arrêter avec ce que le réel a appris ; mettre à jour les chiffres et renvoyer à la bonne étape.
- **Écran** : Horizon, métrique, critère d'arrêt (atteint, échoué, en cours), argent et temps consommés ; trois boutons : continuer (étape 25), réviser l'horizon (étape 4), arrêter ou abandonner le Product Goal ; liste des descendants périmés en cas de révision
- **Bouton** (pour passer à la suite) : Une décision et sa raison sont enregistrées ; aucun ticket perdu entre sprint et backlog ; si v2, chaque descendant périmé est revu ou fermé avant le sprint suivant
- **Sortie** : Décision datée ; éventuellement horizon/AAAA-MM-JJ-v2.md avec diff-v1-v2.md et lineage/a-revalider.md ; vélocité à jour ; tickets non Done remis au backlog ; nouvel etat.json
- **Fuite** : Coût déjà dépensé qui pousse à continuer ; horizon réécrit pour correspondre à ce qui a été fait ; nouvelle version qui écrase l'ancienne ; descendants qui continuent comme si rien n'avait changé.
- **Contrôle** (script) : Le script affiche d'abord le critère d'arrêt initial ; le hook d'immuabilité protège les anciennes versions ; check_lineage marque périmé tout nœud dont un ancêtre a changé d'empreinte et bloque le sprint suivant tant qu'il en reste — comparé à : Critère d'arrêt daté, version précédente de l'horizon et graphe de linéage
- **Repo** : main ; nouveau fichier daté, ancien conservé ; tags S-nn-fin et horizon-vN
- **Linéage** : La v2 cite la v1 et les observations qui la motivent ; les descendants de la v1 sont re-parentés ou fermés, vérifié par script.
- **Scrum** : Product Owner ; Product Goal atteint, poursuivi ou abandonné avant le suivant ; seul le PO peut annuler un Sprint dont le Goal est obsolète ; le Sprint suivant commence aussitôt
- Notions : N01, N07, N13, N15, N19, N20, N23, N24 · Sources : prod-sonnet-2, prod-opus-1, prod-sonnet-1, prod-opus-2, ia

## Transverses

- **Moteur du bouton (machine à états du SaaS)** : Un écran par étape ; etat.json est modifié seulement par un script, après exécution de la condition du bouton ; « Suivant » ne s'active que si elle est vraie. L'agent ne peut pas s'accorder le passage. Pour une condition humaine, le script enregistre qui a validé, quand et sur quelle empreinte : il vérifie la forme, pas l'attention. État et historique des passages journalisés en ajout seul ; tu vois toujours où tu en es et ce qui vient ensuite. (étapes 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48)
- **Scripts** : Tout ce qui est copie, comptage, comparaison, assemblage ou vérification de structure : check_ossature, figer, lint-gabarit, lineage, check_ticket, dor, dod, velocite, daily, contrat, fuite-stats, dashboard-gen. Rangés dans scripts/, chacun avec un cas sain et un cas piégé. Les longues commandes vivent dans des fichiers, pas en ligne (propriété 19). (étapes 1, 3, 4, 8, 10, 12, 16, 22, 24, 27, 28, 31, 32, 34, 35, 39, 40, 42, 44, 45, 47, 48)
- **Hooks Claude Code** : SessionStart : injecte le contrat en un seul message, et réinjecte règles et contrat après résumé automatique (matcher compact). PreToolUse : refuse l'écriture hors périmètre, dans les tests validés, et avant observation. Stop : refuse « fini » sans preuve. Les règles « jamais » sortent du texte pour devenir des hooks, chacun relié à une règle R-xx et testé. Un hook ne verrouille que la structure, pas le jugement. (étapes 9, 10, 35, 38)
- **Hooks git** : pre-commit : immuabilité des fichiers horizon/*-v*.md, registres en ajout seul, statut ready interdit sans DoR, lint et périmètre. commit-msg : trailers « Ticket: » et « Lineage: » obligatoires, ticket existant. post-merge : vérification de la chaîne complète. (étapes 1, 3, 10, 27, 39, 42, 44, 48)
- **CI** : Rejoue en environnement propre, sur chaque PR : tests, lint des gabarits, DoR, DoD scriptée, check_lineage, empreintes des fichiers figés et tests négatifs des verrous. Bloque la fusion sur main si un contrôle est rouge ; on ne se fie jamais au poste local. (étapes 1, 3, 10, 16, 24, 27, 28, 36, 39, 40, 44)
- **Gestion du repository** : main toujours utilisable et protégée ; une branche par unité (horizon/H-xxx, docs/*, backlog/*, sprint/S-nn, ticket/T-xxx, retro/S-nn) et un worktree par ticket ; fusion squash par PR uniquement ; commits « type(T-xxx): … » avec trailers ; tags aux jalons (horizon-vN, chaine-v1, S-nn-debut/fin) ; fichiers datés figés jamais écrasés ; registres générés ou en ajout seul, jamais édités à la main ; une séance Claude Code neuve par ticket. (étapes 1, 3, 6, 7, 9, 10, 12, 13, 14, 15, 18, 20, 23, 29, 32, 35, 38, 39, 44, 48)
- **Gabarits doc-template-* et tool-template-*** : Imposent sections, pointeurs « ⮌ hérite », critères oui/non, périmètres et contrat Meyer. Le lint des gabarits transforme les ruptures R1 à R4 en contrôles par script. (étapes 9, 12, 13, 14, 15, 21, 22, 23, 24, 34)
- **Linéage de bout en bout** : Chaîne : horizon v0 → v1 → métrique → interview → MRD → BRD → PRD → SRD → Product Goal → epic → ticket → ticket du jour → contrat → critère → test → commit → fusion → retour réel. Chaque nœud porte id, parent, parent_hash et provenance. Le script prouve le squelette (existence, unicité, couverture à 100 %, fraîcheur, absence d'orphelin et de cycle) ; la justesse (chair) est jugée par juge aveugle puis par toi sur tirage au sort. Une version amont modifiée périme ses descendants jusqu'à revalidation. (étapes 3, 4, 5, 6, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 23, 24, 27, 30, 32, 34, 39, 40, 44, 48)
- **Fuites propres au linéage** : Nommées et bornées : lien absent ou orphelin (script) ; parent modifié après l'enfant (empreinte périmée) ; enfant manquant (couverture) ; lien existant mais faux (juge puis tirage au sort humain) ; parent inventé (champ provenance, « sans parent » autorisé et signalé) ; réserve perdue en héritage ou en résumé (comparaison exacte, relecture) ; récit sans preuve (passation générée) ; commit fourre-tout (périmètre). Zéro fuite est impossible : la fuite est bornée, mesurée et tracée. (étapes 6, 12, 16, 17, 18, 39, 42, 45, 48)
- **Registre et taux de fuite** : registres/fuites.jsonl en ajout seul : étape de naissance, étape de détection, contrôle qui a raté, coût. Le taux se mesure par erreurs plantées et par échantillons tirés au sort rejugés par toi ; zéro erreur sur n essais laisse un taux possible jusqu'à environ 3/n. Une fuite vue deux fois devient un mécanisme. (étapes 17, 18, 40, 41, 42, 45, 47)
- **Isolation des agents et contamination** : Séance neuve par tâche, contrat comme seule entrée donné en un seul message, déclaration de contamination, observation avant action, juge séparé du producteur, un seul agent par périmètre. Une séance neuve du même modèle n'est pas un juge indépendant : le réel et toi restez les contrôles les plus éloignés. (étapes 4, 7, 11, 15, 17, 26, 33, 35, 37, 38, 41)
- **Juges et audit aveugle** : Séances neuves ou autre modèle qui ne voient ni la conversation ni les raisons ; grilles oui/non avec citation obligatoire ; degré d'altérité enregistré (séance neuve, autre modèle, plus tard, autre humain, réel). Le producteur ne se juge jamais lui-même (propriété 11). (étapes 4, 7, 11, 12, 13, 14, 15, 17, 20, 23, 30, 41, 42)
- **Provenance et statut de preuve** : Chaque choix porte provenance humain ou IA et sa source ; chaque affirmation porte un statut sur une échelle fermée et un lien vers sa preuve. Le script refuse une affirmation sans preuve. (étapes 5, 6, 12, 25, 32, 41, 45, 46)
- **Versionnement daté** : Une version par fichier daté et figé (AAAA-MM-JJ), jamais écrasée ; l'écart entre versions montre ce qui a été appris. S'applique à l'horizon, au contrat d'horizon, au protocole, au contrat-type, à la DoD et à la DoR. (étapes 3, 6, 8, 9, 21, 22, 47, 48)
- **Rôles Scrum en duo** : Toi : Product Owner (une personne, seul à ordonner le backlog et à pouvoir annuler un sprint), Scrum Master aidé de scripts pour les timebox et les obstacles, et recette. Developers : agents Claude Code et toi. C'est une adaptation inspirée de Scrum : le Guide 2020 décrit une équipe de personnes et déclare qu'une mise en œuvre partielle ou modifiée n'est pas Scrum. DoR et vélocité sont des pratiques hors guide. (étapes 9, 10, 19, 25, 26, 29, 30, 31, 43, 46, 47, 48)
- **Pool de rôles** : 52 rôles versionnés, enrichis de théorèmes et d'heuristiques de séance. On ne mobilise que ceux liés à un risque du ticket. Un enrichissement n'entre dans le pool qu'après la rétrospective, ta validation et la trace de l'incident ou de la séance d'origine. (étapes 26, 33, 34, 47)
- **Tableau de bord du PO** : Répond à trois questions : où en est-on, est-ce que ça avance, est-ce que tout est respecté. Généré uniquement depuis git, la CI et les registres. Affiché aux rituels où il sert une décision ; un indicateur qui ne change aucune décision est retiré. (étapes 28, 31, 46, 47, 48)
- **Budget, vélocité et temps** : Suit dollars et temps par séance, par sprint et jusqu'au Product Goal, avec plafonds. Calcul seulement à partir des items Done passés (empirisme) ; affiché comme prévision, jamais comme engagement. (étapes 8, 19, 28, 29, 31, 32, 38, 46, 47, 48)
- **Garde-fou de l'attention humaine** : Ton attention est le goulot et le seul contrôle non corrélé : un écran demande une seule décision, des règles d'arrêt bon marché sont fixées d'avance, le coût des contrôles est comparé au travail, et l'alerte « contrôle devenu projet » se déclenche quand le dispositif remplace le projet. (étapes 5, 8, 21, 22, 43, 47)
