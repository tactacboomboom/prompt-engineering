# Séance AQ : tour 1, partie F (étapes 31 à 33)

- Date : 2026-12-10 · début 16:27 (fourni par l'utilisateur) · type : Exécution
- Kernel : `seances/AP-partie-e-etapes-28-a-30/kernel-AQ.md`
- But : faire passer le projet « livre PDF en livre audio » (`projet-livre-audio/`, dépôt public `tactacboomboom/projet-livre-audio`) par les étapes 31 à 33 du SaaS v1 (ossature v2, lignes 409 à 449), un commit par étape, sur la branche `sprint/S-01`.
- Fait quand : bouton 33 franchi à la lettre ou contourné, et les commits sur GitHub. **Atteint.**

## Sorties (dans `projet-livre-audio/`)
| étape | sortie | bouton |
|---|---|---|
| 31 Daily Scrum en duo | `scripts/daily.py` (7 règles, 7 cas piégés), `sprints/S-01/daily/2026-12-10.md` | franchi par script ; obstacles de l'utilisateur : « je sais pas » ; contourné : tenu la veille du début du sprint ; chronomètre = horodatage du script |
| 32 Go du ticket du jour | `scripts/go.py` (7 règles, 7 cas piégés), `etat.json` (T-001-1 en cours, empreintes du ticket, de ses parents jusqu'à H-001@v1 et de la DoR) | franchi par script ; go signé par Claude sur mandat, après le « go stp » de l'utilisateur |
| 33 Équipe du jour | `roles/pool.md` (54 rôles, recopiés de la page de l'utilisateur), `contrats/T-001-1/equipe.yml`, `scripts/equipe.py` (9 règles, 9 cas piégés) | franchi à la lettre : équipe validée par l'utilisateur (« Ok ») ; juge « dans une autre séance » déclaré, pas encore prouvé |

Équipe de T-001-1 : producteur Software Engineer, juge Compliance Engineer, script QA Engineer / SDET ; 9 rôles écartés avec raison.
Commits : `143cf90` (31), `fb7ef7c` (32), `83fe3bc` (33), sur `sprint/S-01`. Vérifié sur un clone neuf depuis GitHub (tous les contrôles et tous les pièges).

## Contrôle (règle D2)
Aucun juge -p : il reste 0,02 $ au budget du sprint, et l'utilisateur voulait aller vite. Contrôle par scripts et cas piégés seuls (noté au registre des fuites). Lecture du pool par un agent web de la session (compris dans le coût de la séance). Coût agents -p : 0 $.

## Étapes qui coincent (2026-12-10)
1. **31, budget du sprint** : 0,70 $ sur 0,72 $ déjà dépensés avant le premier ticket. Les agents du planning et de la découpe (étapes 29 et 30) sont comptés après la dépense figée à l'étape 28.
2. **31, date** : sprint du 11 au 16/12, daily tenu le 10/12.
3. **31, état sans CI** : « fait » = un commit « fait: T-xxx-n » ; la CI ne tourne toujours pas.
4. **33, pool vide** : `roles/` était vide ; le pool vit sur la page de l'utilisateur (clairespecs, onglet Métiers) et compte 54 rôles, pas 52 comme le plan.
5. **Erreur de ma part** : 3 lignes ajoutées au registre des fuites en fins de ligne Unix dans un fichier Windows ; le test du verrou a cassé. Le finding existait déjà (séance AM) : je n'avais pas relu `findings.md` avant de planifier.
6. **Erreur de ma part** : un piège de `go.py` (deux tickets en cours) ne piégeait rien au premier essai ; corrigé (la règle vise « plusieurs en cours », le piège aussi).

## Questions ouvertes
- Budget du sprint épuisé : le relever avant tout agent sur T-001-1 (décision de l'utilisateur).
- 33 points pour 12 de capacité : la date du 16/12 ne tiendra pas (arrêt au 2026-12-20 selon le contrat).
- La CI ne tourne pas (`ci/` → `.github/workflows/`).
- Lecture du plan de l'étape 30 par l'utilisateur toujours non confirmée.
