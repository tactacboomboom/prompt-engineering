# Comprendre la partie E (étapes 28 à 30), comme à un enfant de 5 ans

Image d'ensemble : on part en randonnée d'une semaine. Avant de partir, on regarde combien on peut marcher, où on veut arriver, et on découpe le chemin en journées.

## Étape 28 : combien peut-on porter ?
- **Ce qu'on a fait** : on a compté le travail possible en une semaine (12 points) et l'argent qui reste (3,98 $ sur 10 $). Comme c'est la première semaine, on ne sait pas encore à quelle vitesse on marche : on prend un petit sac d'essai, 3 petites tâches (6 points).
- **À quoi ça sert** : ne pas promettre plus qu'on ne peut porter.
- **Image** : avant la première randonnée, on ne sait pas combien de kilomètres on fait par jour, alors on prévoit court.
- **Squelette ou chair** : squelette (un script calcule et refuse les erreurs) ; la chair, c'est le choix des 3 tâches, fait par Claude sur mandat.

## Étape 29 : où veut-on arriver cette semaine ?
- **Ce qu'on a fait** : une seule phrase de but : « savoir si l'outil tire d'un vrai PDF un texte rangé par chapitres ». Puis les 3 tâches, les dates et l'argent de la semaine.
- **À quoi ça sert** : si une tâche change en route, le but reste ; on sait pourquoi on marche.
- **Image** : « ce soir on dort au refuge », pas « on fait 3 virages ».
- **Squelette ou chair** : le script vérifie qu'il y a un seul but, des tâches prêtes, assez de place ; la chair (le but dit-il pourquoi ?) a été jugée par 2 juges.

## Étape 30 : découper en journées
- **Ce qu'on a fait** : un agent a coupé les 3 tâches en 9 petits morceaux d'une journée au plus, chacun avec ses fichiers à lui.
- **À quoi ça sert** : chaque soir, on peut dire « fait » ou « pas fait ».
- **Image** : chaque randonneur porte son propre sac. Problème : trois morceaux doivent toucher le même sac (`outil/cli.py`). Solution acceptée par toi : ils le portent chacun leur tour, et c'est écrit.
- **Squelette ou chair** : le script vérifie que tout est couvert et que les sacs sont séparés ; un juge aveugle vérifie que chaque morceau se juge le jour même (la chair).
