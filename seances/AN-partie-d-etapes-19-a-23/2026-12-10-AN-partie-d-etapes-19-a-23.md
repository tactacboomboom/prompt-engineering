# Séance AN — tour 1, partie D (étapes 19 à 23)

- Date : 2026-12-10 · début 8:31 (fourni par l'utilisateur) · type : Exécution
- Kernel : `seances/AM-appliquer-corrections-18/kernel-AN.md`
- But : faire passer le projet « livre PDF en livre audio » (`projet-livre-audio/`, déplacé depuis `seances/AJ-tour-1-etapes-1-a-8/projet/` le 2026-12-10) par les étapes 19 à 23 du SaaS v1 (ossature v2, lignes 249 à 313), en notant les étapes qui coincent.
- Fait quand : bouton 23 franchi à la lettre ou contourné, et liste datée des étapes qui coincent.

## Sorties (dans `projet-livre-audio/`)
| étape | sortie | bouton |
|---|---|---|
| 19 Rôles et Product Goal | `scrum/equipe.md`, `backlog/product-goal.md` (PG-001) | contourné (mandat) : script ✓ ; PO, PG et réponses du contrôle tranchés par Claude |
| 20 Epics | `backlog/epics/E-01..E-03.md` (reprises de P-001/E-1..E-3) | contourné (mandat) : couverture et doublons ✓ (script), juge aveugle ✓ (2 juges : les 3 epics servent le PG) ; « rien de plus » validé par Claude |
| 21 DoD | `backlog/DoD.md` v1, `scripts/dod.py` | franchi à la lettre sur 5 lignes (chacune refuse son cas piégé) ; sortie partielle : 5 lignes prescrites sans vérificateur |
| 22 DoR et gabarit | `backlog/DoR.md` v1, `backlog/gabarit-ticket.md`, `scripts/dor.py` | franchi à la lettre : 9 règles = 9 champs = 9 fonctions (`--correspondance`), 9 cas piégés refusés |
| 23 Tickets | `backlog/tickets/T-001..T-012.md` | contourné (mandat) : script ✓ (100 % des epics, rien hors epic, S-xx couverts, DoR en mode rédaction) ; relecture par 2 juges `-p` au lieu d'une séance neuve ; « tu as relu chaque ticket » fait par Claude |

Scripts ajoutés : `scripts/backlog.py` (squelette 19, 20, 23 ; `--prouver` : 7 pièges), `scripts/dor.py`, `scripts/dod.py`. Outils de séance ici : `sceller.py`, `tickets.py`, `juges_an.py`, `juges_an2.py`.

## Contrôle (règle D2)
- Tour 1 : 2 juges (opus 0,38 $, sonnet 0,17 $), entrée 38 888 caractères. Défauts communs corrigés : T-001 et T-008 à deux buts et hors de leur epic ; exigences SRD perdues (messages d'erreur, PyMuPDF, Piper hors ligne, ffmpeg, listes de S-5, motifs de S-6, S-15) ; « 1 semaine » hors PG dans E-03 ; manques : passage corrigé entendu après relance, arrêt motivé, parcours de bout en bout (T-011 et T-012 créés).
- Tour 2 : lignes changées seules (opus 0,24 $, sonnet 0,12 $). Alertes communes fausses (« (note N) » présent mais hors du diff ; parent_prd omis par mon script). Aucun défaut créé vu par les deux juges : arrêt. 5 défauts vus par un seul juge au registre des fuites.
- Coût agents : 0,90 $ pour les juges, plus 0,14 $ pour le contrôle du déplacement (annoncé : 0,45 $ + environ 0,10 $). Le tour 2 a coûté 0,36 $ : le diff faisait 125 lignes, car les tickets avaient été régénérés.

## Étapes qui coincent (2026-12-10)
1. **19-23, git** : chaque étape prescrit un commit, une branche ou une PR. Le projet était sauvegardé dans le dépôt de Prompt Engineering, une fois par séance, sans branche ni PR. J'ai d'abord écrit « pas de dépôt git » : c'était faux, et ça a créé une urgence inutile (vu de l'intérieur du dossier, sans regarder le dépôt parent). Corrigé en fin de séance : le projet a son propre dépôt privé, avec ses 4 séances d'historique. Les serrures n'acceptent qu'un seul numéro d'étape par commit.
2. **19, PO « nommé »** : le dépôt est public, donc le PO reste « l'utilisateur », sans nom.
3. **19, empreinte de H-001@v1** : le contrat de l'horizon cite le champ `sha256` de v1 (41db…), alors que le linéage utilise l'empreinte du fichier (6b6f…). Deux conventions coexistent pour le même parent.
4. **19, budget** : le budget du PG (10 USD, « somme du registre des appels ») compte aussi le coût du SaaS lui-même : 4,53 $ sont déjà dépensés avant la moindre ligne de code de l'outil.
5. **19, PG ≈ horizon** : avec n = 1, le Product Goal est presque une copie de l'horizon (fuite nommée par l'étape) ; seuls la date et le verdict unique l'en distinguent.
6. **20, agent prescrit** : les epics existaient déjà dans le PRD (E-1 à E-3). L'étape 20 n'a fait que les recopier ; elle ne dit pas comment réutiliser les epics du PRD.
7. **21, DoD** : 5 lignes de la sortie prescrite n'ont aucun vérificateur qui s'exécute (CI jamais lancée, pas de linter, trailer sans commit, périmètre sans `git diff`, passation sans format) ; la règle « chaque ligne → R-xx » force des rattachements faibles (tests → R-10).
8. **22 ↔ 23, taille** : la DoR exige une taille d'un jour au plus, l'étape 23 écrit « taille vide ». Aucun ticket n'est donc « prêt » à la sortie de 23 ; `--redaction` saute DR-7.
9. **23, chemin** : l'ossature place les tickets dans `backlog/tickets/` ; l'étape 1 a créé `tickets/` à la racine (vide).
10. **23, fuite « exigence perdue »** : ma première lecture du SRD a manqué S-17 (le texte contenait « | ») et les tickets inventaient des noms de commande. C'est `backlog.py` qui l'a vu (S-17 sans ticket). Les juges ont ensuite trouvé 13 autres exigences perdues : le script voit qu'un S-xx est cité, pas qu'il est repris en entier.
11. **23, juge sur diff** : un juge qui ne voit que les lignes changées signale comme absentes des lignes restées hors du diff (3 alertes fausses sur 5 au tour 2). Il faut joindre le ticket entier, ou dire au juge que les autres lignes existent.
12. **Défaut de structure (S-5)** : le filtre ne retire que des blocs entiers, alors que l'appel de note se trouve dans un bloc gardé (vu par un seul juge, au registre).

## Questions ouvertes du kernel (non traitées, hors du micro-point)
Q1 (O-3 sans parent), Q2 (5 défauts AM), Q3 (jointure horizon ↔ MRD, lisibilité), Q4 (ledger AM) : inchangées.

## Clôture
- Séance close le 2026-12-10, durée 2 h 02 (barre d'état), contexte 99 % (KR-MISS). Agents -p : 1,04 $ (juges 0,90 $, contrôle du déplacement 0,14 $), en plus de 5,68 $.
- Projet sorti vers `projet-livre-audio/`, dépôt propre `tactacboomboom/projet-livre-audio` (public, historique AJ à AN). Le dépôt principal ne le suit plus.
- Fichiers de clôture : `comprendre-D.md`, `kernel-AO.md`, findings (section AN), ligne du ledger.
