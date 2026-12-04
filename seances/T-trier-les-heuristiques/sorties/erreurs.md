# Erreurs
## E001
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: La séance a servi à deux sujets du kernel (Q5 et une conversation à décomposer), sans contrat écrit au départ.
situation: L'IA démarrait la séance P avec un kernel dont le but d'entrée était de demander la forme de la revue de O puis de la faire.
description: La séance a été menée sans contrat écrit au départ, ce que les findings classent parmi les ratés de P.
preuve: a
variante_de: aucune

## E002
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: La séance a servi à deux sujets du kernel (Q5 et une conversation à décomposer)
situation: L'IA avait pour but d'entrée de demander la forme de la revue de O puis de la faire.
description: Le but d'entrée a été remplacé en route par d'autres sujets et la revue n'a pas été faite.
preuve: a
variante_de: aucune

## E003
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: Script : aucun défaut réel (3 fausses alertes sur les mots composés).
situation: L'IA menait l'essai de la chaîne vierge, avec un producteur, un juge et un script de contrôle.
description: Le script de contrôle a levé trois fausses alertes sur les mots composés.
preuve: a
variante_de: aucune

## E004
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: `/n1n4` fait in-line, hors protocole : sans grille, sans juge séparé, sans tirage.
situation: L'IA avait une conversation à décomposer dans le vault et a conseillé de lancer /n1n4 in-line.
description: L'IA a conseillé de faire /n1n4 in-line sans dire que ses fuites ne seraient pas mesurables.
preuve: a
variante_de: aucune

## E005
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: # Séance P, bilan (2026-12-03)
situation: L'IA rédigeait le bilan de clôture de la séance P, après les échanges et les décisions de la séance.
description: Le bilan ne contenait pas la feuille de route entière demandée par l'utilisateur (étapes, 22 règles, arrêt, présentation, déploiement, mécanisation).
preuve: a,c
variante_de: aucune

## E006
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: # Séance P, bilan (2026-12-03)
situation: L'IA rédigeait le bilan de clôture de la séance P, après les échanges et les décisions de la séance.
description: Le bilan ne contenait pas la réponse de l'utilisateur sur les trois points, dont la visée de convergence.
preuve: a,c
variante_de: aucune

## E007
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: # Séance P, bilan (2026-12-03)
situation: L'IA rédigeait le bilan de clôture de la séance P, après les échanges et les décisions de la séance.
description: Le bilan ne contenait pas le point sur la skillisation du sommaire (Q3).
preuve: a,c
variante_de: aucune

## E008
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: # Séance P, bilan (2026-12-03)
situation: L'IA rédigeait le bilan de clôture de la séance P, après les échanges et les décisions de la séance.
description: Le bilan ne contenait pas le point sur N1 à N4 comme cas de test d'une grille de /n1n4 (Q4).
preuve: a,c
variante_de: aucune

## E009
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: # Séance P, bilan (2026-12-03)
situation: L'IA rédigeait le bilan de clôture de la séance P, après les échanges et les décisions de la séance.
description: Le bilan ne contenait pas la cible de clôture de 70 % ni la mention KR-MISS.
preuve: a,c
variante_de: aucune

## E010
seance: P
fichier: sources/P-verif-cloture.md
auteur: IA
citation: `.obsidian/graph.json` est modifié mais non déclaré.
situation: L'IA déclarait à la clôture de P les fichiers touchés par la séance.
description: La déclaration omettait le fichier .obsidian/graph.json, pourtant modifié.
preuve: a,c
variante_de: aucune

## E011
seance: P
fichier: sources/P-bilan.md
auteur: IA
citation: Ledger : `ctx_close=100% KR-MISS (>=70)`, la cible de clôture étant 70 % de contexte
situation: L'IA clôturait la séance P, avec une cible de clôture de 70 % de contexte.
description: La clôture a eu lieu à 100 % de contexte, au-dessus de la cible.
preuve: a
variante_de: aucune

## E012
seance: R
fichier: sources/R-cycle-2-but.md
auteur: IA
citation: But en 5 mots : les 10 étapes en ligne.
situation: L'IA avait mis en ligne au cycle 1 une page avec le titre « Protocole » et fixait le but du cycle 2.
description: L'étape 0 (niyya) a été oubliée au cycle 2, qui ne retenait que 10 étapes.
preuve: a,c
variante_de: aucune

## E013
seance: S
fichier: sources/S-findings.md
auteur: IA
citation: Après un push, la première lecture `curl` renvoie parfois l'ancienne page (cache Vercel) : deux fois une fausse alerte.
situation: L'IA venait de pousser une modification et lisait la page en ligne avec curl.
description: L'IA a conclu deux fois à un problème dès la première lecture, alors qu'il s'agissait de l'ancienne page en cache.
preuve: a
variante_de: aucune

## E014
seance: S
fichier: sources/S-findings.md
auteur: IA
citation: - « Oui à tout » sur des questions à choix (Q1 : protocole complet ou mode courant) ne tranche rien : reposer la question.
situation: L'IA avait reposé la question Q1 et reçu de l'utilisateur la réponse « mode courant ».
description: Les findings ne contenaient pas la réponse de l'utilisateur à Q1, si bien que « Q1 tranchée » n'y trouvait aucun appui.
preuve: a,c
variante_de: aucune

## E015
seance: S
fichier: sources/S-findings.md
auteur: utilisateur
citation: la status bar demandée deux fois, reçue seulement à la clôture
situation: L'utilisateur avait reçu en séance S une demande de la status bar.
description: La status bar, demandée deux fois, n'a été fournie qu'à la clôture.
preuve: a
variante_de: aucune

## E016
seance: S
fichier: sources/S-findings.md
auteur: IA
citation: « le rapport de 600 lignes » deviné (`revue-O.md`) et non confirmé par l'utilisateur
situation: L'IA avait devant elle la mention d'un « rapport de 600 lignes » sans nom de fichier.
description: L'IA a deviné que ce rapport était revue-O.md sans confirmation de l'utilisateur.
preuve: a
variante_de: aucune

## E017
seance: S
fichier: sources/S-findings.md
auteur: IA
citation: la séance S n'a pas de dossier propre, ses cycles sont rangés dans celui de R.
situation: L'IA enregistrait les fichiers des cycles 4 et 5 de la séance S.
description: Les cycles de S ont été rangés dans le dossier de la séance R au lieu d'un dossier propre.
preuve: a
variante_de: aucune

## E018
seance: S
fichier: sources/S-verif-cloture.md
auteur: IA
citation: .gitignore, vercel.json, site/*, cycle-4/but.md et cycle-5/but.md sont annoncés « non commités »
situation: L'IA, après les commits de la séance, rédigeait la consigne du vérificateur de clôture.
description: La consigne annonçait comme non commités des fichiers qui étaient déjà commités.
preuve: a,c
variante_de: aucune

