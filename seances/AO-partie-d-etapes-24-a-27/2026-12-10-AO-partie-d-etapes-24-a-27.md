# Séance AO : tour 1, partie D (étapes 24 à 27)

- Date : 2026-12-10 · début 10:44 (fourni par l'utilisateur) · type : Exécution
- Kernel : `seances/AN-partie-d-etapes-19-a-23/kernel-AO.md`
- But : faire passer le projet « livre PDF en livre audio » (`projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`) par les étapes 24 à 27 du SaaS v1 (ossature v2, lignes 314 à 365), un commit par étape, en notant les étapes qui coincent.
- Fait quand : bouton 27 franchi à la lettre ou contourné, et les 4 commits sur GitHub.

## Sorties (dans `projet-livre-audio/`)
| étape | sortie | bouton |
|---|---|---|
| 24 Forme des tickets | `scripts/check_ticket.py` (16 cas piégés), `ci/tickets.yml` | franchi à la lettre après 2 corrections : S-17 rendu au linéage, T-009 ordonné après T-007 |
| 25 Ordre du backlog | `backlog/ordre.md`, `scripts/ordre.py` (8 cas piégés) | contourné (mandat) : tout passe sauf la provenance humaine |
| 26 Affinage et tailles | T-004 découpé (T-004, T-013, T-014), critères précisés, `backlog/estimations.md` | contourné : T-012 garde une question bloquante (quel livre), réponses et tailles confirmées par Claude |
| 27 Porte DoR | `scripts/dor.py --porte` (3 cas piégés), `backlog/ready.md`, `scrum/capacite.md`, `.githooks/pre-commit` | franchi à la lettre : 13 ready, T-012 candidat, 12 points ready en tête = capacité 12 |

Commits : `401c76a` (24), `f7ce7b9` (24, réparation), `0da0d86` (25), `1f643eb` (26), `db57a8d` (27). Vérifié sur un clone neuf depuis GitHub.
Outils de séance ici : `estimer.py`, `juges_ao.py`, `juges_ao2.py`, `reponses-t2.md`.

## Contrôle (règle D2)
- Estimateurs (étape 26) : opus, sonnet, haiku, sessions neuves sans l'avis du PO. Tour 1 sur 12 tickets (0,45 $) : T-004 à 5 pour les trois, T-008 en désaccord (3, 2, 5). Tour 2 sur 5 tickets avec les réponses du PO (0,24 $) : tout à 3 ou moins, sauf T-012 (haiku 5). Taille retenue : médiane.
- Juges, tour 1 (0,42 $) : 2 défauts créés par l'affinage, vus par les deux : appel de note noté nulle part (et ma réponse étiquetée « SRD » à tort), règle de garde de la préface de l'auteur perdue dans T-014. Corrigés. Fausses alertes communes : « motif » de T-010 et date de T-012, dont le parent (Product Goal) n'était pas dans l'entrée.
- Juges, tour 2 réduit (0,24 $) : aucun défaut créé vu par les deux : arrêt. Vus par un seul juge, au registre des fuites.
- Coût agents : 1,35 $ (annoncé : environ 1,10 $, plafond 1,50 $).

## Étapes qui coincent (2026-12-10)
1. **Dépôt cassé depuis AN** : git avait les fins de ligne Unix, le disque celles de Windows, et les empreintes du linéage sont calculées sur le disque. Un clone neuf refusait l'horizon figé, toute la chaîne et les 12 tickets. Vu par hasard, parce qu'un diff montrait des fichiers entiers changés. Réparé (54 fichiers, contenu inchangé), au prix d'un 2ᵉ commit pour l'étape 24.
2. **24, S-17 hors du linéage depuis l'étape 16** : `oui|non` coupait la ligne du tableau. `lineage.py` ne l'a jamais vu ; c'est le contrôle des tickets qui l'a trouvé.
3. **24, CI** : `ci/` n'est pas `.github/workflows/` : la CI écrite ne tourne pas.
4. **25, un seul ordre possible** : les dépendances de l'étape 23 enchaînent tous les tickets ; elles mêlent l'ordre d'exécution de l'outil et l'ordre de construction. Le plus gros risque (la voix, T-008) ne peut pas monter.
5. **25 ↔ 26, taille** : le score de l'étape 25 divise par la taille, qui n'existe qu'à l'étape 26.
6. **26 ↔ 22, deux échelles de taille** : points 1, 2, 3, 5 contre « ≤ 1 jour » dans la DoR. Points dans `ordre.md` et `estimations.md`, « ≤ 1 jour » dans le ticket.
7. **26, découpage** : le gabarit fermé n'a pas de champ pour le ticket parent ; noté dans la provenance.
8. **26, le PO ne peut pas tout déléguer** : « quel livre ? » n'a qu'une source, l'utilisateur.
9. **27, capacité** : aucune étape avant 27 ne la fixe. 12 points fixés sur mandat ; le backlog en compte 33 : l'échéance du 2026-12-16 ne peut pas être tenue (Q1, maintenant chiffrée).
10. **Erreur de ma part** : commit de l'étape 26 fait alors qu'un contrôle échouait (commandes enchaînées par « ; »). Piège corrigé au commit suivant.

## Questions ouvertes du kernel
- Q1 (date du 16/12) : confirmée, 33 points pour 12 de capacité.
- Q2 (budget) : agents de la séance 1,35 $ de plus.
- Q3 (5 défauts vus par un seul juge, taille vide contre ≤ 1 jour) : la taille est réglée (étape 26) ; les 5 défauts restent au registre.
- Q4 (ledger AN) : non traitée.
- Nouvelle : quel livre de ta liste pour T-012, et où est son PDF ? → réglée : voir « Livre test » plus bas.

## Livre test (T-012), après le bouton 27
- VF du Guide Scrum 2020 : licence CC BY-SA 4.0, texte lisible, mais aucun signet : l'outil s'arrêterait aux chapitres (S-4).
- VO : signets présents, mais l'horizon veut un livre déjà en français, lu sans traduction : écartée.
- Choix de l'utilisateur : la VF, avec des signets ajoutés à la main. Claude les a posés sur une copie (10 chapitres, pages prises dans la table des matières imprimée, texte identique à l'original), à côté de l'original, hors du dépôt. `pypdf` installé pour ça.
- T-012 : question → « aucune », livre nommé dans le critère ; 14 tickets ready sur 14. Commit `479a04b` (second commit de l'étape 27, noté au registre des fuites).
- Réserve : poser les signets, c'est préparer le matériel de l'outil, en avance sur la partie G.

## Clôture
- Fin : 3 h 22 (status bar), 38 % de contexte, 6,42 $ de session + 1,35 $ d'agents -p.
- Partie D finie (étapes 19 à 27). Suite : partie E (Sprint, étapes 28 à 30).
- Heuristiques : non évaluées (fichier du vault introuvable sur cette machine).

