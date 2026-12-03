# Étape 2 : réponses de l'utilisateur (2026-12-03)

Questions : `questions-fusionnees.md` (groupe CHANGE de `tri.md`). Réponses mot pour mot.

## Lot 1 : de quoi on parle
- F2 : TOUT du début de la session à /clear.
- F3 : celui que tu viens de ranger [IA : `protocole/protocole-ia.md`, v0]
- F6 : constats + évaluation + corrections
- F7 : TOUTE LA seance
- F8 : aucune limite finalement
- F9 : une heuristique qui se stack dans un pool d'heuristique
- F13 : s'enchainer

Note de l'IA : F8 contredit « au plus trois » de `but.md` ; selon le protocole, le but passe en version suivante à l'étape 2 (à faire en fin d'étape 2, par l'utilisateur).

## Lot 2 : métriques, 1re partie
- F14 : aussi d'autres mesures (qualité, itérations, messages, tokens, erreurs)
- F15 : les métriques sont produites en premier
- F19 : plusieurs à la fois
- F20 : les étapes de travail observées en séance qu'on va comparer à la fin aux étapes du protocoles. L'idée dans un horizon c'est que on est tellement vérouillé mes sessions que je sois obligé de suivre le protocole à la lettre et que limite si je veux parler de dois faire un /btw
- F21 : oui
- F22 : d'une norme du protocole
- F23 : de traces ou de mesures objectives, d'un relevé de l'utilisateur
- F24 : calculer l'écart entre prévu et réel
- F25 : tous

## Lot 3 : métriques, 2e partie
- F26 : on peut la déduire ou la retrouver ailleurs dans les logs de la sessions en calculant l'écart entre les bloc de Q/R de la session
- F27 : case vide
- F28 : le constat à revérifier que aucune données existe
- F29 : a ce qu'il parrait tout mais c'est faux il faut aller chercher ailleurs dans les logs enregistré en json par anthropic de la session qui reste pendant 30 jours qu'on a modifier à 1 an.
- F31 : seule source
- F33 : calculer et retraiter
- F34 : signaler

Note de l'IA : F31 (« seule source ») contredit F26 et F29 (chercher dans les logs JSON de la session).
Correction de l'utilisateur : « f31 ok cest pas la seule source. »

## Lot 4 : fuites
- F35 : aussi autre chose à ton choix
- F36 : tous les écarts, même mineurs ou sans effet
- F37 : TOUT trié par type
- F38 : ok à ton choix
- F39 : un script qui calcul il faut mécaniser cela
- F40 : les 2
- F41 : celle de sa cause première
- F42 : avant la séance
- F43 : détection par IA et script indépendants
- F44 : seulement à un écart jamais repéré

Note de l'IA : F35 et F38 délégués à l'IA (« à ton choix ») ; le choix n'est pas fait en ligne, il est laissé aux étapes 3 à 6 (critères, grille, cas limites tranchés par l'utilisateur).

## Lot 5 : changements
- F45 : comme un texte prêt à insérer dans le protocole sans le prendre au pied de la lettre car il y a des fuite. Cest une vue de l'esprit comme si c'était fonctionnelle et qu'il fallait le faire.
- F46 : oui [IA : écrit « f45 oui » par l'utilisateur, placé en F46 par l'ordre des réponses]
- F47 : que le changement l'empêche de se reproduire
- F48 : oui
- F49 : selon les normes industrielles
- F54 : pour l'instant rien du tout c'est juste une vue de l'esprit "les changements à faire".
- F58 : tout contenu

## Non tranchées
- 28 questions classées DÉTAIL (`tri.md`).

## Points de `but.md` contredits ou complétés par les réponses (relevé de l'IA, sans choix)
| Dans `but.md` | Réponses |
|---|---|
| « au plus trois corrections », « Trois changements au plus » | F8 : aucune limite |
| « tiré de contrat-O.md » | F26, F29, F31 : aussi les logs JSON de la session |
| « prévu contre réel » | F22 : le prévu vient d'une norme du protocole (le v0 n'en contient aucune) |
| « rien sur les étapes 0 à 3 » | F28, F29 : à revérifier dans les logs |
| « Je valides ou rejettes chaque changement » | F54 : rien pour l'instant, « vue de l'esprit » |
| (absent du but) | F9 : heuristique dans un pool · F13 : la V1 s'enchaîne · F20 : étapes observées comparées au protocole · F39, F43 : détection par script et IA indépendants |
