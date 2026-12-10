# Comprendre la séance AM, comme à un enfant de 5 ans

Séance AM = on revient sur l'étape 18 (partie C) : réparer ce que l'audit avait trouvé, avant de passer à la partie D.

## 1. Le daily
- **Fait :** on a regardé où on en est (fin de la partie C), ce qui menace (contexte, 18 corrections en attente) et choisi le travail du jour.
- **Sert à :** ne pas construire la partie D sur un mur fêlé.
- **Image :** avant de partir en promenade, on regarde la météo et si on a ses chaussures.
- **Squelette ou chair :** squelette (le vrai daily, étape 31, n'existe pas encore : pas de sprint).

## 2. Appliquer les 18 corrections
- **Fait :** Claude a réparé les lignes des docs MRD, BRD, PRD, SRD que les juges de l'étape 17 avaient signalées. 7 décisions ont changé en route : on ne vide pas une case obligatoire pour une phrase fautive ; on ne touche pas aux mots de l'utilisateur dans l'interview.
- **Sert à :** que chaque phrase d'un doc ait un parent qui la porte, sans inventer ni perdre.
- **Image :** recoller les briques fêlées, sans casser le mur entier pour une brique.
- **Squelette ou chair :** chair (est-ce que la phrase dit juste).

## 3. Le script squelette
- **Fait :** un programme a vérifié sans IA : seules les lignes prévues ont changé, rien n'est ajouté ni perdu, les parents existent, plus d'ancien texte, chaque décision a sa réparation, verrous et linéage verts. Il a trouvé 2 vraies fautes de Claude (fins de ligne qui cassaient un verrou ; 4 décisions non nommées).
- **Sert à :** prouver que la réparation n'a pas abîmé autre chose.
- **Image :** la règle du maçon : chaque brique est-elle à sa place ?
- **Squelette ou chair :** squelette.

## 4. Deux juges de modèles différents
- **Fait :** deux IA (Opus et Sonnet), isolées, sans outils, ont lu avant/après. 11 corrigés, 7 changements de décision justifiés ; 2 défauts vus par les deux (O-3, S-9).
- **Sert à :** juger le sens, ce qu'un script ne sait pas faire. Deux modèles = deux paires d'yeux différentes.
- **Image :** deux maîtres tapent sur le mur pour voir s'il sonne creux.
- **Squelette ou chair :** chair.

## 5. Le tour de convergence
- **Fait :** S-9 et S-4 réparés ; les deux juges ne relisent que ces lignes ; règle : on s'arrête si aucun défaut nouveau. Résultat : 3/3 réglés, 0 nouveau → arrêt. O-3 (routine quotidienne sans parent) va au carnet : c'est un trou de structure.
- **Sert à :** ne pas boucler sans fin ; un juge trouve toujours quelque chose.
- **Image :** on frotte les taches ; le trou du pull, on le note pour le recoudre.
- **Squelette ou chair :** les deux (règle d'arrêt = squelette ; verdicts = chair).

## 6. Commit et clôture
- **Fait :** tout est rangé dans git, avec le coût (0,66 $ d'agents).
- **Sert à :** pouvoir revenir en arrière et savoir ce qui a coûté quoi.
- **Image :** la photo du mur réparé dans l'album.
- **Squelette ou chair :** squelette.
