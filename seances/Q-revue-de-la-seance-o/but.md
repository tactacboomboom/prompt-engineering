# But : revue de la séance O (v2, fin de l'étape 2 du protocole IA, 2026-12-03)

Ne change pas pendant la boucle. L'IA n'y touche pas.

## But
Objet : faire le bilan de toute la séance O (du début de la session au /clear), premier tour du protocole IA v0 (`protocole/protocole-ia.md`) : constats, évaluation et corrections du protocole, sans limite de nombre. La rédaction de la V1 s'enchaîne ensuite.

Critères de succès :
1. Métriques d'abord (produites en premier) : un tableau avec une ligne par étape de travail observée en séance, même sans donnée (case vide). Mesures : coûts en argent, tokens, contexte et temps, et aussi qualité, itérations, messages, erreurs. Pour chaque mesure : le prévu (d'une norme du protocole), le réel (traces, mesures objectives ou relevé de l'utilisateur) et l'écart calculé. Durées : tous les temps (horloge, calcul de l'IA, utilisateur), déduites au besoin de l'écart entre les blocs question/réponse. Sources : contrat-O.md et les logs JSON de la session ; vérifier dans les logs qu'aucune donnée n'existe sur les étapes 0 à 3. Données calculées et retraitées ; contradictions signalées.
2. Étapes : les étapes observées en séance sont comparées à celles du protocole.
3. Fuites : une fuite est un écart au protocole, une information sortie de son cadre, une perte de contexte ou un dépassement de coût. Sont aussi listés les écarts qu'aucune règle écrite ne couvre, marqués « sans règle ». Tous les écarts, même mineurs, de l'IA comme de l'utilisateur, triés par type. Chacun avec l'étape de sa cause première (ou « avant la séance ») et l'étape où il a été vu, ou « non vu » s'il n'a jamais été repéré. Détection par un script et par une IA indépendants.
4. Changements : sans limite de nombre. Chacun rédigé comme un texte prêt à insérer dans le protocole, sur une règle différente des autres, appuyé sur au moins une fuite (une fuite « non vue » compte), tel qu'il empêche la fuite de se reproduire. Chaque correction est une heuristique qui rejoint un pool d'heuristiques.
5. Pas de validation pour l'instant : les changements sont une « vue de l'esprit ». L'IA n'ajoute aucun contenu non demandé.

## Origine
- v1 (étape 0) : texte proposé par l'IA, repris par l'utilisateur sans le point 4 (arrêt à 45 min ou 70 % de contexte).
- v2 (fin de l'étape 2) : rédigé par l'IA à la demande de l'utilisateur (« fais le pour moi j'ai passé 1h à répondre à tes 40 questions j'en ai marre »), à partir des réponses de `etape2-reponses.md`. F35, F38 et F49 choisis par l'IA à la demande de l'utilisateur (« choisi pour moi selon les usages des normes industrielles ») ; horizon de F20 laissé hors du but (« f20 ok »). Validé par l'utilisateur (« ok »).
