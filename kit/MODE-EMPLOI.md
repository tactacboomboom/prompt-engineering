# Mode d'emploi : une séance avec mon système

Mon système = **le protocole, avec l'atelier, et le concept de l'horizon et du micro but par séance.**
Moi, je donne le sens : l'horizon, le micro but, et je tranche. L'agent fait le reste et prouve ce qu'il dit.
Il y a 5 temps, toujours dans le même ordre.

## 1. Horizon : où je vais
- Fichier `horizon/AAAA-MM-JJ.md` : mon but global, **100 % mes mots**, rien d'autre.
- Il n'est jamais modifié. Quand mon but change, j'écris un nouveau fichier daté. C'est la date la plus récente qui compte.
- Il change rarement. C'est lui qui donne la direction à tous les micro buts.
- S'il n'existe pas encore : l'agent me demande mon but et recopie mes mots, sans rien y ajouter.

## 2. Micro but : ce que je fais aujourd'hui
- Au début de la séance, j'écris en une ou deux phrases ce que je veux aujourd'hui. L'agent recopie ces mots tels quels dans `micro/AAAA-MM-JJ.md` (plusieurs séances le même jour : `AAAA-MM-JJ-<lettre>.md`).
- L'agent met ensuite ce but en forme avec le gabarit de `porte.md` :
  « Aujourd'hui je [verbe] [objet], pour [partie de l'horizon], c'est fait quand [preuve visible]. »
- Il ajoute une DoD, c'est-à-dire 2 à 4 phrases vérifiables par oui ou non. Chaque phrase cite entre crochets mes mots exacts : ["…"].
- S'il y a une ambiguïté, l'agent me pose **une** question à la fois. Il ne choisit pas à ma place.

## 3. Porte : le micro but est-il bon ?
On ne commence que si les 5 réponses sont oui (`porte.md`) :
1. Il est relié à l'horizon.
2. Il tient en une séance (moins de 70 % du contexte).
3. La preuve vient du réel, pas d'un « j'ai rempli ».
4. La preuve se juge par oui ou non.
5. On peut échouer.

Si une réponse est non, l'agent recoupe un but plus petit. Je valide le texte final, puis on démarre.

## 4. Atelier : faire le travail
- Par défaut, on prend la solution la plus simple : l'agent travaille seul, dans la séance.
- On passe à l'atelier (dépôt privé `atelier`) seulement si le travail demande plusieurs agents ou un jugement indépendant. L'atelier, c'est un contrat (`contrat.json`) qui décrit des étapes, puis des agents neufs qui écrivent chacun dans leur propre dossier de sortie. Le lanceur vérifie chaque sortie et arrête tout au premier échec. Le travail est ensuite jugé par **2 juges neufs** qui ne voient pas ce que le producteur dit de son propre travail.
- En mode atelier, avant de lancer des agents, l'agent répond à `controles.md` : son équipe, sa stratégie, chaque contrôle (forme ou sens, comparé à quoi) et l'erreur qui passerait en cascade. Je valide sa réponse.
- Avant de lancer des agents, l'agent annonce leur nombre et leur coût, et il attend mon accord.
- Pour isoler les agents, on lance l'atelier depuis un dossier sans espace dans le chemin et hors de mes projets.

## 5. Clôture : ce qui reste
- L'agent relit la DoD phrase par phrase et répond oui ou non, avec la preuve.
- Les erreurs et les leçons de la séance vont dans `findings.md`.
- Il écrit une note de passation pour la séance suivante (avec `/goedel` si la commande existe). On commite.
- Une séance compte même si tout n'est pas fini : on livre vite, on ajuste vite.

## Démarrer
Ouvrir Claude dans le dossier du projet et dire : « lis MODE-EMPLOI.md et démarre ».
