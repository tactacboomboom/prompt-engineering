# Séance AF : assembler ma version avec le vault et les travaux (2026-12-08)

Micro but (mots de l'utilisateur) : `micro/2026-12-08-AF.md`. Début 15:41. Kernel d'entrée : `seances/AE-comparer-vision-et-systeme/kernel-AF.md`.

## Contrat (validé par l'utilisateur : « go valide »)

« Aujourd'hui j'assemble ma version (27 pièces, 41 tags) avec les connaissances du vault et de mes travaux, pour ["mon système prêt à l'emploi pour un tour 1 avec un projet"], c'est fait quand un fichier daté donne, pour chaque pièce, ce que le vault et les travaux y ajoutent, avec la source. »

Hors séance : publication sur l'URL Vercel, puis tour 1 avec un projet (["Ensuite publié sur URL vercel. Ensuite, je peux faire un projet"]).

Changement de périmètre par rapport à AE : le vault, exclu en AE (côté « tête »), devient une source (["la plus part de ce que je veux se trouvent dans le vault"]).

DoD :
1. Les notes non vides du vault sont toutes passées, compté par script ["la plus part de ce que je veux se trouvent dans le vault"].
2. Chacune des 27 pièces a ses ajouts ou « rien trouvé » ; chaque ajout cite sa source, citation vérifiée par script ["ma version renforcée par les connaissances de mes travaux"].
3. Les 188 « ? » de AE sont tranchés par un 3e modèle (choix de l'utilisateur : « B »).
4. L'utilisateur dit oui au fichier ["prêt à l'emploi"].

## Contrôles (réponse à `kit/controles.md`)

- L1, 188 « ? » : 3e modèle (Fable) à l'aveugle sur les extraits ; majorité sur 3 votes, comptée par script ; ids rendus = ids envoyés.
- L2, vault : notes en 8 lots (sans couper une note) ; chaque lot lu par Opus et Sonnet à l'aveugle ; « oui » = même paire note ↔ pièce chez les deux ; sinon le 3e modèle tranche. Couverture : chaque note rendue (script). Citations retrouvées mot pour mot dans la note (script).
- L3, fichier final : assemblé par script ; 27 pièces présentes (script) ; 2 juges neufs à l'aveugle sur 30 ajouts tirés au sort, verdicts comptés par script.
- Erreur en cascade : un lot mal lu → « rien trouvé » à tort → pièce vide dans la version publiée. Parade : 2 modèles par lot, couverture, arrêt au premier lot manquant.
- Coût estimé : ~21 agents, ~15 $ (12 à 25 $). Accord de l'utilisateur : « n'importe quel prix ».

## Résultat (validé par l'utilisateur : « oui »)

Livrable : `2026-12-08-AF-systeme-v2.md` (version 2 du système, publiable). Détail pièce par pièce, avec chemins privés : `prive/2026-12-08-AF-version-renforcee.md` (local).

Précision de l'utilisateur en cours de séance : le but est de ["compléter ma vision de mon système en la renforçant. Ou bien que tu mette en évidance où je me suis trompé"] ; les notions absentes ["c'est jsute que je l'ai oublié de le mentionner"]. Ajout demandé : `PROMPT ENGINEERING/3 - SOURCES` (22 propriétés des IA).

| Étape | Agents | Coût | Contrôle |
|---|---|---|---|
| L1 : 188 « ? » de AE, 3e modèle (Fable) | 2 | 1,32 $ | 188/188 rendus · 88 oui, 100 non |
| L2 : vault, 8 lots × Opus + Sonnet | 16 | 11,02 $ | 140/140 notes · 1 citation absente sur 1 248 · 427 accords, 356 désaccords |
| L2b : désaccords tranchés par Fable | 4 | 3,38 $ | 356/356 rendus |
| Juges (30 ajouts tirés au sort) | 2 | 0,27 $ | 27 oui, 2 non, 1 désaccord |
| L4 : verdict par pièce, Opus + Sonnet | 2 | 1,78 $ | 16/16 citations d'erreurs retrouvées |
| L5 : 41 tags rangés (3 modèles) | 3 | 1,84 $ | accord bloc Opus/Sonnet 34/41 ; 3 sans majorité |
| L6 : 22 propriétés des IA (3 modèles) | 3 | 0,57 $ | 22/22 rendus ; 1 sans majorité |
| Test Fable | 1 | 0,07 $ | |
| **Total** | **33** | **20,25 $** | estimé 15 $ (12 à 25 $) |

Verdicts (27 pièces) : renforce 17 · mixte ou désaccord 5 · contredit 1 · trou 4. Erreurs relevées par les 2 modèles : « sans fuites », « les mesures qui vont déterminer des heuristiques », « un set d'axiomes, mécanisable via hook », « data visualisation, des dashboard/whiteboard ». Trous : « Jira », « plusieurs PO », « réunion simulée », « les métrics dans references ».

DoD :
1. oui : 140/140 notes rendues par les 2 modèles (script).
2. oui : 27/27 pièces ont des ajouts ou « rien trouvé » ; citations vérifiées par script (1 écartée).
3. oui : 188/188 « ? » tranchés par Fable.
4. oui : « oui » de l'utilisateur.
