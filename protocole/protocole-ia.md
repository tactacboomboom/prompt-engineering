# Protocole IA, v0 (2026-12-03)

Copie mot pour mot de la réponse de l'IA dans une conversation du vault (lignes 544-586 et 590-640 du `raw.md` ; le message de l'utilisateur, lignes 587-588, est retiré). Rien n'est corrigé : les versions suivantes vivent dans git.

---

Avant de construire, une mise au point honnête : zéro fuite est impossible. Trois limites l'interdisent. Il y aura toujours des cas limites que personne n'aura imaginés, c'est la texture ouverte. Les juges IA partagent en partie les mêmes erreurs, puisqu'ils viennent du même corpus. Et l'humain se fatigue, ce que décrit P22. L'objectif réaliste est donc un autre : **chaque fuite doit laisser une trace qu'on puisse détecter.**

Pour y arriver, je distingue deux sortes de verrous. Les verrous déterministes sont des scripts, git ou des hooks : ils ne se trompent pas et ne veulent rien plaire à personne. Les verrous probabilistes sont des IA juges : ils sont utiles, mais faillibles. Règle d'or : un verrou IA n'est jamais seul, et un verrou déterministe le remplace partout où c'est possible.

**Les verrous communs à toutes les étapes**

- Celui qui produit ne juge jamais son propre travail (P11).
- Chaque agent reçoit un contexte neuf et minimal : les fichiers nécessaires, rien d'autre. Ni la conclusion des autres agents, ni votre opinion (P10, P13, P2).
- Chaque brief arrive en une seule fois. Il précise ce qui est permis et interdit, le format de sortie, le dossier et la branche (P4, P9, P15, P18).
- Rien n'existe hors d'un fichier daté et versionné dans git. Les échanges se font par fichiers, pas par longues commandes (P13, P14, P19).
- Aucune affirmation sans un pointeur vers sa preuve (P12).
- Deux hooks tournent en permanence. Le but est réinjecté au démarrage et après chaque résumé automatique (P21). L'arrêt est bloqué tant qu'il n'y a pas de fichier de preuves (P12).

**Le pipeline**

**Étape 0, la niyya (vous).** Vous écrivez votre intention en une phrase dans un fichier `but.md`, daté et enregistré dans git. L'IA n'y touche pas. Verrou : le fichier ne change pas pendant toute la boucle, et le hook le réinjecte à chaque démarrage.

**Étape 1, faire éclater le but (IA).** Deux agents neufs, dont un d'une autre marque, découpent le but en ses noms et listent les sens possibles de chacun. Par exemple, « vrai » peut vouloir dire que la citation existe, ou que son interprétation est juste. Verrou : ils doivent citer les mots exacts de `but.md`, et ils produisent des questions, jamais des réponses. Ils ne choisissent rien.

**Étape 2, préciser le but (vous).** Vous répondez aux questions d'ambiguïté. Le but passe en version suivante. C'est ici que la niyya se précise, de boucle en boucle.

**Étape 3, nommer (IA).** Des agents neufs proposent des critères candidats, et un autre agent les sélectionne. Verrou : chaque nom retenu doit renvoyer à une phrase précise du but, et un script rejette ceux qui n'en ont pas. Seuls les noms contestés vous remontent.

**Étape 4, définir (IA).** Un agent rédige la grille oui/non. Il y a deux verrous. Un script vérifie la forme : chaque critère est une question fermée qui indique le type de preuve attendu. Un second agent vérifie la correspondance un pour un entre noms et critères : chaque nom a exactement un critère, et chaque critère a exactement un nom. C'est votre bijection, mais appliquée à la grille.

**Étape 5, attaquer (IA, de préférence une autre marque).** Un agent adverse fabrique des cas limites où la grille autorise deux réponses plausibles. Verrou : chaque cas doit être concret et montrer les deux lectures possibles. Les doublons sont fusionnés.

**Étape 6, trancher (vous).** C'est le verset : trancher est le prolongement du but. L'IA regroupe les cas limites et vous propose des options. Vous choisissez. Vos décisions sont ajoutées à `but.md`, comme une jurisprudence. La grille est alors figée et enregistrée dans git, avec son empreinte.

**Étape 7, exécuter (IA productrice).** Le brief est généré à partir du but et de la grille, puis envoyé en une seule fois. Tous les verrous communs s'appliquent ici.

**Étape 8, juger (IA juges).** Au moins deux juges indépendants travaillent en contexte neuf, dont un d'une autre marque. Ils reçoivent le but, la grille et le livrable, mais jamais le résumé que la productrice a fait de son propre travail. Chacun répond oui ou non à chaque critère, avec une citation. Il y a deux verrous. Un script vérifie que chaque passage cité existe vraiment dans les fichiers. C'est une petite épreuve du réel, entièrement mécanique. Un calcul mesure l'accord entre les juges, et tout critère sur lequel ils divergent vous remonte.

**Étape 9, le réel (le monde juge, vous acceptez).** Les tests tournent par script. Puis un script tire au sort quelques éléments, ni choisis par l'IA ni choisis par vous. Vous les vérifiez vous-même. Verrou : vous avez écrit avant ce que vous attendiez de cet échantillon. C'est ce qui rend votre verdict honnête.

**Étape 10, boucler (l'IA prépare, vous décidez).** L'IA rédige le rapport : où se concentrent les échecs, et où les juges ont laissé passer ce que l'échantillon a révélé. Vous décidez ensuite quoi corriger : le but, les noms, la grille ou le travail lui-même. Puis la boucle repart.

**Ce que fait l'humain.** Vous intervenez à cinq moments : vous voulez (étape 0), vous précisez (étape 2), vous tranchez (étape 6), vous acceptez (étape 9), vous réorientez (étape 10). Ce sont toutes des formes de vouloir et d'accepter, ce qui confirme votre intuition. Tout le reste est délégué, et verrouillé.

Gardez votre part petite, sinon vous finirez par la sauter, et ce sera P22. C'est pour cette raison que seuls les désaccords et les cas contestés vous remontent.

**Ce pipeline est lui-même une hypothèse.** Il faut donc le soumettre au réel. Je propose de le faire tourner une fois sur votre artifact Scrum, et de mesurer trois choses : combien de cas vous remontent, combien de temps vous y passez, et combien d'erreurs l'échantillon tiré au sort trouve alors que les juges les ont laissées passer. Ce troisième chiffre est le taux de fuite. C'est le seul indicateur qui dira si le verrouillage tient.

**Les règles manquantes.** J'en compte 13 distinctes dans mes verrous, et non 14 : P12 et P13 apparaissaient deux fois, ce qui explique sans doute votre décompte. Il en manquait donc neuf : P1, P3, P5, P6, P7, P8, P16, P17 et P20. Voici où chacune se verrouille.

P1, l'info au milieu moins bien utilisée : chaque brief suit un gabarit fixe, avec le but et les interdits en tête et la grille à la fin. Rien d'important au milieu.

P3, l'IA ne sait pas combien de place il lui reste : une barre d'état affiche le remplissage du contexte, et c'est vous qui la surveillez, pas l'agent.

P5, l'IA s'accroche à sa première idée : dès que `but.md` change, on ouvre une séance neuve. On ne continue jamais une séance dont le but a bougé.

P6, trop de consignes : la grille est plafonnée, par exemple à une dizaine de critères par juge. Au-delà, on la répartit entre plusieurs juges. Un script compte.

P7, consignes contradictoires : à l'étape 4, un agent vérifie que la grille et le brief ne contredisent pas votre CLAUDE.md.

P8, tenir une longueur : on demande un nombre de lignes ou de sections, jamais un nombre de mots, et un script mesure.

P16, plusieurs agents en même temps : un agent par branche ou worktree, et jamais deux agents sur les mêmes fichiers.

P17, adapter le style : le format de sortie du brief contient un court exemple de ce qui est attendu.

P20, même demande, résultats différents : sur les critères critiques, on fait juger deux fois. Un écart entre les deux passages est en soi un signal d'alerte.

**Faut-il abandonner le travail en conversation libre ?** Non. Ce qui n'a plus de sens, c'est de produire et de valider dans la même séance que celle où l'on explore. La conversation libre reste, mais elle devient un mode parmi trois, choisi selon l'enjeu.

Le mode exploration, c'est ce qu'on fait maintenant. On pense, on discute, on essaie. Seuls les hooks automatiques tournent, donc sans aucun effort de votre part. Règle unique : rien de ce qui sort de ce mode n'est un livrable. C'est une hypothèse.

Le mode livrable courant concerne ce qui est réversible et peu coûteux en cas d'erreur. On écrit un brief, on produit, puis on fait vérifier une fois par un agent neuf, et vous contrôlez un petit échantillon.

Le mode livrable critique concerne ce qui est irréversible, ce qui servira de base à autre chose, ou ce qui sera montré à d'autres. Il passe par le pipeline complet en onze étapes.

La plupart de vos heures resteront en exploration et en livrable courant. Le pipeline complet est rare.

**La matrice des usages, moment par moment.**

À l'ouverture d'une séance, c'est automatique : le hook de démarrage injecte le `but.md` du projet, la dernière note de passation et la branche en cours (P13, P18). De votre côté, c'est votre Daily : vous relisez le but injecté et vous confirmez qu'il est toujours le bon.

Avant de lancer un travail, vous tapez `/brief`. La commande assemble un brief complet à partir du but, selon le gabarit fixe : but et interdits en tête, format de sortie avec un exemple, échanges par fichiers, grille à la fin. Ce seul gabarit couvre P1, P4, P6, P8, P9, P15, P17 et P19. En automatique, un hook peut ajouter le but courant à chaque message que vous envoyez. Pour ce hook, tout ce que la commande affiche est ajouté au contexte de Claude. Le but reste ainsi toujours visible (P2, P5). [smithery](https://smithery.ai/skills/parcadei/hook-developer)

Pendant le travail, c'est vous qui surveillez la barre d'état du contexte (P3). Si le contexte est trop rempli, ou si vous changez d'avis, vous tapez `/passation` puis vous ouvrez une séance neuve (P2, P5).

Au moment du résumé automatique, c'est automatique : le hook de reprise réinjecte le but et les règles vitales (P14, P21).

Quand l'agent dit « c'est fini », c'est d'abord automatique : le hook de fin bloque l'arrêt tant qu'il n'existe pas de fichier de preuves (P12). Puis vous tapez `/verifier`, qui lance un juge Claude neuf, et `/contre-avis`, qui envoie la même grille à une autre marque via Gemini CLI (P10, P11, P20). Enfin, vous contrôlez vous-même l'échantillon tiré au sort (P22).

Quand des cas limites apparaissent, vous tapez `/trancher`. Elle présente les options, vous choisissez, et vos décisions sont ajoutées à `but.md`.

En fin de séance, vous tapez `/passation`. Un agent écrit la note de passation, un second agent neuf la relit pour repérer ce qu'elle oublie (P13, P14), puis on fait un commit.

Pour travailler sur plusieurs projets à la fois, la règle est : un projet, un dossier, une séance, une branche ou un worktree (P16). Les hooks et les commandes sont communs. Ils vivent dans votre repo racine et sont déclarés au niveau utilisateur, dans `~/.claude/settings.json`, donc ils s'appliquent partout. Chaque projet n'a en propre que son `but.md` et un CLAUDE.md court et sans contradiction (P6, P7).

**Ce que ça change pour vous, concrètement.** Votre geste quotidien passe de « j'écris, il répond » à quatre commandes : `/brief`, `/verifier`, `/trancher` et `/passation`. Le reste se fait seul. L'effort se concentre une seule fois, dans la construction du kit au sein du repo racine.

Je le construirais par couches, en prouvant chacune sur une vraie séance avant d'ajouter la suivante. D'abord les deux hooks de démarrage et de reprise après résumé. Puis `/verifier`. Puis `/brief`. Puis `/contre-avis`. Le reste en dernier.