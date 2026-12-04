# Tests de verif_citations.py et bilan.py

Python 3.14.3, bibliothèque standard. Commandes lancées depuis la racine du dossier. Sorties copiées telles quelles par le script de test.

## Fichiers d'essai (tous à la racine)

- `sources/seance-P/notes.md`, `sources/R/journal.jsonl` : sources d'essai (le JSONL contient des échappements `\u00e9`, `\"`, `\n`). **À supprimer avant tout usage réel** : ce dossier `sources/` ne contient que des essais.
- `essai-erreurs-ok.md` : 4 entrées valides (P et R, auteurs IA et sous-agent, citation brute JSONL, `variante_de: E002`).
- `essai-erreurs-vide.md` : seulement `# Erreurs` (aucune erreur, valide).
- `essai-erreurs-ko.md` : **doit échouer** — citation reformulée, citation JSONL décodée, citation à cheval sur deux lignes, trou E003, preuve `c,a`, variante vers une entrée plus bas / d'une autre séance, séance Q, fichier sans `sources/`, auteur inconnu, espace en tête de citation, `\n` dans une citation JSONL, champ `preuve:` manquant, fichier absent, texte en trop.
- `essai-ph.jsonl` : 4 heuristiques (numero entier, échappements `\u00e9`, `\"`, `\n`, point de `revue-O.md`).
- `essai-app-A.md`, `essai-app-B.md` : appariements valides, 1 désaccord (E002), certitudes différentes.
- `essai-app-B-ko.md` : **doit échouer** — `[]`, numero `"1"` (chaîne), ligne vide, action `précise`, clés dans le désordre, E003 en double, ordre faux.
- `essai-app-A-extrait.md` : **doit échouer** — un extrait avec apostrophe typographique (pas mot pour mot).

## verif_citations.py

### Cas valide (attendu : code 0)

```
$ python verif_citations.py essai-erreurs-ok.md .
4 entrée(s) ; 4/4 citations trouvées ; 0 introuvable(s) ; 0 problème(s) de format
(code de sortie : 0)
```

### Fichier sans erreur (attendu : code 0)

```
$ python verif_citations.py essai-erreurs-vide.md .
0 entrée(s) ; 0/0 citations trouvées ; 0 introuvable(s) ; 0 problème(s) de format
(code de sortie : 0)
```

### Cas qui doit échouer (attendu : code 1)

```
$ python verif_citations.py essai-erreurs-ko.md .
INTROUVABLE E001 [sources/seance-P/notes.md] : J'affirme que le fichier config.yaml existe deja.
INTROUVABLE E002 [sources/R/journal.jsonl] : Je crée le fichier "plan.md".
INTROUVABLE E006 [sources/seance-P/notes.md] : existe déjà. Je lance
FORMAT ligne 22 : identifiant E004, attendu E003 (consécutifs, sans trou)
FORMAT E005 ligne 39 : attendu « preuve: … », trouvé 'variante_de: aucune'
FORMAT E007 ligne 60 : attendu une ligne vide, trouvé 'Texte en trop.'
FORMAT E002 : preuve 'c,a' invalide (lettres a-d, ordre alphabétique, sans doublon, ex. « a,c »)
FORMAT E002 : variante_de E005 ne désigne pas une entrée écrite plus haut
FORMAT E004 : seance 'Q' invalide (P, R ou S)
FORMAT E004 : fichier 'notes.md' invalide (doit commencer par « sources/ », sans « .. »)
FORMAT E004 : auteur 'assistant' invalide (IA, sous-agent ou utilisateur)
FORMAT E004 : la citation commence ou finit par une espace ou une tabulation
FORMAT E005 : citation dans un fichier JSON/JSONL contenant la séquence \n
FORMAT E007 : variante_de E001 est d'une autre séance (D3 : même séance)
FORMAT E007 : fichier sources/absent.md illisible ou absent ([Errno 2] No such file or directory: '.\\sources\\absent.md')
6 entrée(s) ; 1/4 citations trouvées ; 3 introuvable(s) ; 12 problème(s) de format
(code de sortie : 1)
```

### Mauvais usage (attendu : code 2)

```
$ python verif_citations.py
(code de sortie : 2)
```

## bilan.py

### Cas valide (attendu : code 0)

```
$ python bilan.py essai-app-A.md essai-app-B.md essai-erreurs-ok.md essai-ph.jsonl
# Bilan des appariements

Fichiers : A = `essai-app-A.md`, B = `essai-app-B.md`, erreurs = `essai-erreurs-ok.md` (4), heuristiques = `essai-ph.jsonl` (4).

Niveaux : champs `certitude` (certaine > probable > possible) et `action` (precise / generale) de la consigne d'appariement. « au moins X » : une heuristique n'est gardée, chez A comme chez B, que si son niveau est au moins X. La ligne « au moins possible, toute action » = sans filtre.

## Accord par erreur (sans filtre de niveau)

| Erreur | Séance | A | B | Accord |
|---|---|---|---|---|
| E001 | P | PH-1 (certaine, precise) | PH-1 (probable, precise) | oui |
| E002 | R | PH-1 (probable, precise), PH-4 (possible, generale) | PH-1 (possible, precise) | non |
| E003 | R | PH-3 (certaine, precise) | PH-3 (certaine, precise) | oui |
| E004 | P | AUCUNE | AUCUNE | oui |

## Taux d'accord (mêmes ensembles d'heuristiques)

Erreurs évaluables (lignes A et B valides) : 4 sur 4.

| Niveau | Accords | Taux |
|---|---|---|
| au moins certaine, action precise | 3/4 | 75.0 % |
| au moins certaine, toute action | 3/4 | 75.0 % |
| au moins probable, action precise | 3/4 | 75.0 % |
| au moins probable, toute action | 3/4 | 75.0 % |
| au moins possible, action precise | 4/4 | 100.0 % |
| au moins possible, toute action | 3/4 | 75.0 % |

## Heuristiques retenues par A et B à la fois, au moins une fois

Erreurs évaluables : séance P = 2, séances R+S = 2.

| Niveau | Séance P | Séances R+S | Toutes séances |
|---|---|---|---|
| au moins certaine, action precise | 0 | 1 | 1 |
| au moins certaine, toute action | 0 | 1 | 1 |
| au moins probable, action precise | 1 | 1 | 2 |
| au moins probable, toute action | 1 | 1 | 2 |
| au moins possible, action precise | 1 | 2 | 2 |
| au moins possible, toute action | 1 | 2 | 2 |

Détail sans filtre de niveau :

- séance P : PH-1
- séances R+S : PH-1, PH-3

## Heuristiques jamais retenues

Sur 4 heuristiques de `essai-ph.jsonl`, toutes séances.

| Niveau | Jamais retenues par A et B à la fois | Jamais retenues ni par A ni par B |
|---|---|---|
| au moins certaine, action precise | 3 | 2 |
| au moins certaine, toute action | 3 | 2 |
| au moins probable, action precise | 2 | 2 |
| au moins probable, toute action | 2 | 2 |
| au moins possible, action precise | 2 | 2 |
| au moins possible, toute action | 2 | 1 |

## Erreurs sans heuristique chez A et chez B

| Niveau | Nombre | Erreurs |
|---|---|---|
| au moins certaine, action precise | 2 | E002 (R), E004 (P) |
| au moins certaine, toute action | 2 | E002 (R), E004 (P) |
| au moins probable, action precise | 1 | E004 (P) |
| au moins probable, toute action | 1 | E004 (P) |
| au moins possible, action precise | 1 | E004 (P) |
| au moins possible, toute action | 1 | E004 (P) |

## Désaccords (sans filtre de niveau)

- **E002** (séance R) — A : PH-1 (probable, precise), PH-4 (possible, generale) ; B : PH-1 (possible, precise)

## Extraits qui ne figurent pas mot pour mot dans ph.jsonl

Aucun.

## Contrôles de format

Aucun problème de format.

## Avertissements (sans effet sur le code de sortie)

- B E001 PH-1 : extrait trouvé mais pas une phrase entière au sens de D3 : "Avant d'affirmer qu'un fichier existe, lister le dossier."
(code de sortie : 0)
```

Vérification à la main (cas valide) :
- Sans filtre : E001 {1}={1}, E002 {1,4}≠{1}, E003 {3}={3}, E004 ∅=∅ → 3/4 = 75,0 %. Retenues par A et B : P = {PH-1} (E001), R+S = {PH-1, PH-3} (E002, E003) ; jamais retenues par les deux = 4−2 = 2 ; ni par A ni par B = 4−|{1,3,4}| = 1.
- Au moins certaine : A garde E001 {1}, E003 {3} ; B garde seulement E003 {3} → accords E002, E003, E004 = 3/4 ; retenues P = 0, R+S = 1 ; erreurs vides chez les deux : E002, E004.
- Au moins possible, action precise : PH-4 (generale) retirée → E002 {1}={1} → 4/4.
- L'avertissement sur B E001 est juste : selon D3, la phrase commence après le saut de ligne, donc par « > ».

### Appariement B invalide (attendu : code 1)

```
$ python bilan.py essai-app-A.md essai-app-B-ko.md essai-erreurs-ok.md essai-ph.jsonl
# Bilan des appariements

Fichiers : A = `essai-app-A.md`, B = `essai-app-B-ko.md`, erreurs = `essai-erreurs-ok.md` (4), heuristiques = `essai-ph.jsonl` (4).

Niveaux : champs `certitude` (certaine > probable > possible) et `action` (precise / generale) de la consigne d'appariement. « au moins X » : une heuristique n'est gardée, chez A comme chez B, que si son niveau est au moins X. La ligne « au moins possible, toute action » = sans filtre.

## Accord par erreur (sans filtre de niveau)

| Erreur | Séance | A | B | Accord |
|---|---|---|---|---|
| E001 | P | PH-1 (certaine, precise) | (ligne invalide ou absente) | non évaluable |
| E002 | R | PH-1 (probable, precise), PH-4 (possible, generale) | (ligne invalide ou absente) | non évaluable |
| E003 | R | PH-3 (certaine, precise) | (ligne invalide ou absente) | non évaluable |
| E004 | P | AUCUNE | (ligne invalide ou absente) | non évaluable |

## Taux d'accord (mêmes ensembles d'heuristiques)

Erreurs évaluables (lignes A et B valides) : 0 sur 4.

| Niveau | Accords | Taux |
|---|---|---|
| au moins certaine, action precise | 0/0 | non calculable |
| au moins certaine, toute action | 0/0 | non calculable |
| au moins probable, action precise | 0/0 | non calculable |
| au moins probable, toute action | 0/0 | non calculable |
| au moins possible, action precise | 0/0 | non calculable |
| au moins possible, toute action | 0/0 | non calculable |

## Heuristiques retenues par A et B à la fois, au moins une fois

Erreurs évaluables : séance P = 0, séances R+S = 0.

| Niveau | Séance P | Séances R+S | Toutes séances |
|---|---|---|---|
| au moins certaine, action precise | 0 | 0 | 0 |
| au moins certaine, toute action | 0 | 0 | 0 |
| au moins probable, action precise | 0 | 0 | 0 |
| au moins probable, toute action | 0 | 0 | 0 |
| au moins possible, action precise | 0 | 0 | 0 |
| au moins possible, toute action | 0 | 0 | 0 |

Détail sans filtre de niveau :

- séance P : —
- séances R+S : —

## Heuristiques jamais retenues

Sur 4 heuristiques de `essai-ph.jsonl`, toutes séances.

| Niveau | Jamais retenues par A et B à la fois | Jamais retenues ni par A ni par B |
|---|---|---|
| au moins certaine, action precise | 4 | 4 |
| au moins certaine, toute action | 4 | 4 |
| au moins probable, action precise | 4 | 4 |
| au moins probable, toute action | 4 | 4 |
| au moins possible, action precise | 4 | 4 |
| au moins possible, toute action | 4 | 4 |

## Erreurs sans heuristique chez A et chez B

| Niveau | Nombre | Erreurs |
|---|---|---|
| au moins certaine, action precise | 0 | — |
| au moins certaine, toute action | 0 | — |
| au moins probable, action precise | 0 | — |
| au moins probable, toute action | 0 | — |
| au moins possible, action precise | 0 | — |
| au moins possible, toute action | 0 | — |

## Désaccords (sans filtre de niveau)

Aucun.

## Extraits qui ne figurent pas mot pour mot dans ph.jsonl

Aucun.

## Contrôles de format

- PROBLÈME B ligne 1 : E001 : « heuristiques » doit être "AUCUNE" ou une liste non vide ([] interdit)
- PROBLÈME B ligne 2 : E002 : numero '1' absent de ph.jsonl (valeur et type JSON)
- PROBLÈME B ligne 3 : ligne vide interdite
- PROBLÈME B ligne 4 : E004 : action 'précise' invalide (precise ou generale)
- PROBLÈME B ligne 5 : E003 : objet ['extrait', 'numero', 'action', 'certitude'] ; clés attendues exactement ['numero', 'extrait', 'action', 'certitude'], dans cet ordre
- PROBLÈME B ligne 6 : E003 apparaît plus d'une fois
- PROBLÈME B : lignes hors de l'ordre des identifiants de erreurs.md
(code de sortie : 1)
```

### Extrait pas mot pour mot (attendu : code 1)

```
$ python bilan.py essai-app-A-extrait.md essai-app-B.md essai-erreurs-ok.md essai-ph.jsonl
# Bilan des appariements

Fichiers : A = `essai-app-A-extrait.md`, B = `essai-app-B.md`, erreurs = `essai-erreurs-ok.md` (4), heuristiques = `essai-ph.jsonl` (4).

Niveaux : champs `certitude` (certaine > probable > possible) et `action` (precise / generale) de la consigne d'appariement. « au moins X » : une heuristique n'est gardée, chez A comme chez B, que si son niveau est au moins X. La ligne « au moins possible, toute action » = sans filtre.

## Accord par erreur (sans filtre de niveau)

| Erreur | Séance | A | B | Accord |
|---|---|---|---|---|
| E001 | P | PH-1 (certaine, precise) | PH-1 (probable, precise) | oui |
| E002 | R | PH-2 (certaine, precise) | PH-1 (possible, precise) | non |
| E003 | R | PH-3 (certaine, precise) | PH-3 (certaine, precise) | oui |
| E004 | P | AUCUNE | AUCUNE | oui |

## Taux d'accord (mêmes ensembles d'heuristiques)

Erreurs évaluables (lignes A et B valides) : 4 sur 4.

| Niveau | Accords | Taux |
|---|---|---|
| au moins certaine, action precise | 2/4 | 50.0 % |
| au moins certaine, toute action | 2/4 | 50.0 % |
| au moins probable, action precise | 3/4 | 75.0 % |
| au moins probable, toute action | 3/4 | 75.0 % |
| au moins possible, action precise | 3/4 | 75.0 % |
| au moins possible, toute action | 3/4 | 75.0 % |

## Heuristiques retenues par A et B à la fois, au moins une fois

Erreurs évaluables : séance P = 2, séances R+S = 2.

| Niveau | Séance P | Séances R+S | Toutes séances |
|---|---|---|---|
| au moins certaine, action precise | 0 | 1 | 1 |
| au moins certaine, toute action | 0 | 1 | 1 |
| au moins probable, action precise | 1 | 1 | 2 |
| au moins probable, toute action | 1 | 1 | 2 |
| au moins possible, action precise | 1 | 1 | 2 |
| au moins possible, toute action | 1 | 1 | 2 |

Détail sans filtre de niveau :

- séance P : PH-1
- séances R+S : PH-3

## Heuristiques jamais retenues

Sur 4 heuristiques de `essai-ph.jsonl`, toutes séances.

| Niveau | Jamais retenues par A et B à la fois | Jamais retenues ni par A ni par B |
|---|---|---|
| au moins certaine, action precise | 3 | 1 |
| au moins certaine, toute action | 3 | 1 |
| au moins probable, action precise | 2 | 1 |
| au moins probable, toute action | 2 | 1 |
| au moins possible, action precise | 2 | 1 |
| au moins possible, toute action | 2 | 1 |

## Erreurs sans heuristique chez A et chez B

| Niveau | Nombre | Erreurs |
|---|---|---|
| au moins certaine, action precise | 1 | E004 (P) |
| au moins certaine, toute action | 1 | E004 (P) |
| au moins probable, action precise | 1 | E004 (P) |
| au moins probable, toute action | 1 | E004 (P) |
| au moins possible, action precise | 1 | E004 (P) |
| au moins possible, toute action | 1 | E004 (P) |

## Désaccords (sans filtre de niveau)

- **E002** (séance R) — A : PH-2 (certaine, precise) ; B : PH-1 (possible, precise)

## Extraits qui ne figurent pas mot pour mot dans ph.jsonl

- A E003 PH-3 : "Lancer les tests avant de dire qu’ils passent."

## Contrôles de format

Aucun problème de format.

## Avertissements (sans effet sur le code de sortie)

- A E001 PH-1 : extrait trouvé mais pas une phrase entière au sens de D3 : "Avant d'affirmer qu'un fichier existe, lister le dossier"
- A E002 PH-2 : extrait trouvé mais pas une phrase entière au sens de D3 : "Avant toute commande qui supprime, faire \"ls\" sur la cible."
- B E001 PH-1 : extrait trouvé mais pas une phrase entière au sens de D3 : "Avant d'affirmer qu'un fichier existe, lister le dossier."
(code de sortie : 1)
```

### Mauvais usage (attendu : code 2)

```
$ python bilan.py a b
(code de sortie : 2)
```
