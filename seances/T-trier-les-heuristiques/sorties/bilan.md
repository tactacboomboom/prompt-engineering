# Bilan des appariements

Fichiers : A = `~/ateliers/T/4-app-A/appariement.md`, B = `~/ateliers/T/4-app-B/bac-0/appariement.md`, erreurs = `~/ateliers/T/3-releve/erreurs.md` (18), heuristiques = `~/ateliers/T/2b-alignement/ph.jsonl` (55).

Niveaux : champs `certitude` (certaine > probable > possible) et `action` (precise / generale) de la consigne d'appariement. « au moins X » : une heuristique n'est gardée, chez A comme chez B, que si son niveau est au moins X. La ligne « au moins possible, toute action » = sans filtre.

## Accord par erreur (sans filtre de niveau)

| Erreur | Séance | A | B | Accord |
|---|---|---|---|---|
| E001 | P | AUCUNE | AUCUNE | oui |
| E002 | P | AUCUNE | AUCUNE | oui |
| E003 | P | PH-48 (possible, precise) | PH-48 (possible, precise) | oui |
| E004 | P | AUCUNE | AUCUNE | oui |
| E005 | P | AUCUNE | AUCUNE | oui |
| E006 | P | AUCUNE | AUCUNE | oui |
| E007 | P | AUCUNE | AUCUNE | oui |
| E008 | P | AUCUNE | AUCUNE | oui |
| E009 | P | AUCUNE | AUCUNE | oui |
| E010 | P | PH-40 (probable, precise) | PH-40 (probable, precise) | oui |
| E011 | P | PH-18 (probable, precise) | PH-18 (probable, precise) | oui |
| E012 | R | AUCUNE | PH-1 (probable, precise) | non |
| E013 | S | AUCUNE | AUCUNE | oui |
| E014 | S | PH-55 (certaine, precise) | PH-55 (probable, precise) | oui |
| E015 | S | AUCUNE | AUCUNE | oui |
| E016 | S | AUCUNE | AUCUNE | oui |
| E017 | S | PH-2 (possible, precise) | PH-2 (possible, precise) | oui |
| E018 | S | AUCUNE | AUCUNE | oui |

## Taux d'accord (mêmes ensembles d'heuristiques)

Erreurs évaluables (lignes A et B valides) : 18 sur 18.

| Niveau | Accords | Taux |
|---|---|---|
| au moins certaine, action precise | 17/18 | 94.4 % |
| au moins certaine, toute action | 17/18 | 94.4 % |
| au moins probable, action precise | 17/18 | 94.4 % |
| au moins probable, toute action | 17/18 | 94.4 % |
| au moins possible, action precise | 17/18 | 94.4 % |
| au moins possible, toute action | 17/18 | 94.4 % |

## Heuristiques retenues par A et B à la fois, au moins une fois

Erreurs évaluables : séance P = 11, séances R+S = 7.

| Niveau | Séance P | Séances R+S | Toutes séances |
|---|---|---|---|
| au moins certaine, action precise | 0 | 0 | 0 |
| au moins certaine, toute action | 0 | 0 | 0 |
| au moins probable, action precise | 2 | 1 | 3 |
| au moins probable, toute action | 2 | 1 | 3 |
| au moins possible, action precise | 3 | 2 | 5 |
| au moins possible, toute action | 3 | 2 | 5 |

Détail sans filtre de niveau :

- séance P : PH-18, PH-40, PH-48
- séances R+S : PH-2, PH-55

## Heuristiques jamais retenues

Sur 55 heuristiques de `~/ateliers/T/2b-alignement/ph.jsonl`, toutes séances.

| Niveau | Jamais retenues par A et B à la fois | Jamais retenues ni par A ni par B |
|---|---|---|
| au moins certaine, action precise | 55 | 54 |
| au moins certaine, toute action | 55 | 54 |
| au moins probable, action precise | 52 | 51 |
| au moins probable, toute action | 52 | 51 |
| au moins possible, action precise | 50 | 49 |
| au moins possible, toute action | 50 | 49 |

## Erreurs sans heuristique chez A et chez B

| Niveau | Nombre | Erreurs |
|---|---|---|
| au moins certaine, action precise | 17 | E001 (P), E002 (P), E003 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E010 (P), E011 (P), E012 (R), E013 (S), E015 (S), E016 (S), E017 (S), E018 (S) |
| au moins certaine, toute action | 17 | E001 (P), E002 (P), E003 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E010 (P), E011 (P), E012 (R), E013 (S), E015 (S), E016 (S), E017 (S), E018 (S) |
| au moins probable, action precise | 14 | E001 (P), E002 (P), E003 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E013 (S), E015 (S), E016 (S), E017 (S), E018 (S) |
| au moins probable, toute action | 14 | E001 (P), E002 (P), E003 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E013 (S), E015 (S), E016 (S), E017 (S), E018 (S) |
| au moins possible, action precise | 12 | E001 (P), E002 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E013 (S), E015 (S), E016 (S), E018 (S) |
| au moins possible, toute action | 12 | E001 (P), E002 (P), E004 (P), E005 (P), E006 (P), E007 (P), E008 (P), E009 (P), E013 (S), E015 (S), E016 (S), E018 (S) |

## Désaccords (sans filtre de niveau)

- **E012** (séance R) — A : AUCUNE ; B : PH-1 (probable, precise)

## Extraits qui ne figurent pas mot pour mot dans ph.jsonl

Aucun.

## Contrôles de format

Aucun problème de format.
