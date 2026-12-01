# Bilan de la séance N (2026-12-01)

But : en pause. Plan de `contrat-N.md` : étapes 1 et 2 faites ; étape 3 commencée (protocole lu jusqu'à l'étape 3 sur 0 à 10). Arrêt décidé par l'utilisateur.

## Critères du contrat
| Critère | État |
|---|---|
| 1. `contrat-M.md` montré et relu | fait : montré en entier, corrigé, accepté (« non c'est bon on avance stp ») |
| 2. Q1 et Q2 | fait : réponses ci-dessous |
| 3. Questions sur le protocole | en partie : voir « Questions » |
| 4. Vault inchangé | tenu : `c7292b3c69d4a205`, recalculé à la clôture |

## Réponses de l'utilisateur
- Sur la coupure : « c'était une seule conv qui avait cette spécificités. Si y'en a d'autres ce ne sera pas forcément à L111. » Le texte de `contrat-M.md` l'énonçait comme une règle générale ; D1 du kernel N garde cette ambiguïté.
- Contrat N : objet et critères résumés dans le chat à sa demande ; accord explicite non donné sur les critères 2 à 4, proposés par l'IA. Seul signal : « on avance stp ».
- Q1, types : « [nom masqué] tu peux la mettre dans méthode ». Le dossier de fiches, proposé hors types par l'IA, passe en « méthode ». Les quatre autres lignes proposées n'ont pas été corrigées : acceptation déduite par l'IA, non dite.
- Q1, comptage (un concept compte 1 par conversation où la décomposition l'a rattaché) : « go ». Règle gardée.
- Q2, critères 2 et 3 du contrat M : « garder ». Réponse unique, lue comme valant pour les deux. Ils sont reportés, pas faits en N.
- Conséquence : le classement « méthode » de la séance M est périmé, non recalculé.

## Questions de l'utilisateur sur le protocole
Aucun « compris » explicite : « répondu » ne vaut pas confirmation.
| Question | État |
|---|---|
| Je réponds dans la session ou dans un `.md` ? | répondu ; première réponse illisible (« trop de texte »), seconde : « voilà c'est mieux » ; confirmation non obtenue |
| Une instance pour orchestrer, le reste en instance neuve ? | répondu : « D'accord, très intéressant » ; les termes restent à définir ; confirmation non obtenue |
| La discussion produit (A) ou une instance neuve (B) ? | répondu par un raisonnement, pas une mesure ; « très intéressant » ; confirmation non obtenue |
| Pourquoi l'étape 3 n'est-elle pas l'étape 2 ? | répondu en partie ; non close |

Lecture étape par étape : 0, 1, 2 « ok » ; 3 « pas compris. trop abstrait » ; 4 à 10 non lues avec lui. Les étapes 0 à 3 sont « à mieux travailler ».

## Ordre de travail voulu par l'utilisateur
« construire le pipeline du protocole avec les altérités de toutes natures, les étapes, les moments ou l'humain et ou l'IA joue leur rôle. Ensuite, il faudrait ranger les 22 règles dans la ou les meilleures étapes du pipeline. Ensuite il faudra ranger les concepts dans la ou les meilleures étapes du pipeline. Ensuite on verra ce qu'on fait. »

Sur le backlog : « on n'ajoute pas 6b tout de suite comme ça. Justement, on va d'abord bien bosser ce protocole IA. » ; « Chaque chose en son temps. » (6b = backlog entre les étapes 6 et 7.)

## Pipeline, brouillon jamais validé
Degrés d'altérité lus dans le texte, sauf `[déduit]`.
| Étape | Humain | IA | Altérité |
|---|---|---|---|
| 0 vouloir (arrêt) | écrit l'intention | n'y touche pas | git, hook |
| 1 éclater | – | 2 agents, questions seulement | contexte neuf, autre marque |
| 2 préciser (arrêt) | répond | – | humain `[déduit]` |
| 3 nommer | noms contestés | propose, sélectionne | contexte neuf, autre agent, script |
| 4 définir | – | grille oui/non | second agent, script |
| 5 attaquer | – | cas limites | autre marque, « de préférence » |
| 6 trancher (arrêt) | choisit | regroupe, propose | humain `[déduit]`, git |
| 7 exécuter | – | produit | contexte neuf |
| 8 juger | désaccords | 2 juges ou plus | contexte neuf, autre marque, script |
| 9 le réel (arrêt) | écrit son attente avant, vérifie, accepte | – | réel, tirage au sort ; temps `[déduit]` |
| 10 réorienter (arrêt) | décide | rapport | humain `[déduit]` |

## Constats de l'IA sur la source (extraits lus seulement)
- Étape 0 : `but.md` ne change pas ; étapes 2 et 6 : il change.
- Étape 3 : un verrou contre les noms en trop, aucun trouvé contre les noms oubliés.
- Entre 6 et 7, aucun découpage du travail trouvé. L'utilisateur y voit un trou.

## Mis de côté par l'utilisateur
- Appliquer le protocole au protocole (« boostrap »).
- Définir « petite production », « sans enjeu », « à enjeu » ; puis les termes de chaque étape. Un hook de tri des demandes : rien de mécanisé.
- Backlog entre 6 et 7 : non ajouté tout de suite.
- Étude mesurée A contre B.
- Chaîne MRD, BRD, PRD, SRD, code, et leurs métriques.

## Contrôle du contrat N
Un agent neuf, à l'aveugle (48 784 tokens ; 25 000 à 45 000 annoncés) : 8 manques. Contrat complété ensuite, jamais rejugé.

## Limites
Contexte : 43 % annoncé par l'utilisateur. Heure de début non fournie. À la clôture : 52 % (status bar). Le contrat N prévoyait de ne rien placer sans demande : l'utilisateur l'a demandé, rien n'est encore placé.
