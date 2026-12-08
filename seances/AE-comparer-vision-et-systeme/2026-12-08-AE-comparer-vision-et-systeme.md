# Séance AE : comparer la vision et le système construit (2026-12-08)

Micro but (mots de l'utilisateur) : `micro/2026-12-08-AE.md`. Début 14:56. Kernel d'entrée : `seances/AD-attributs-du-systeme/kernel-AE.md`.

## Contrat (validé par l'utilisateur : « oui, valide »)

« Aujourd'hui je formalise les questions de comparaison, puis je récupère, dans ces 3 sources, les travaux des 6 blocs, pour ["assembler toutes les pièces du puzzle"], c'est fait quand un fichier daté donne les questions (figées avant la récupération), puis, bloc par bloc, les travaux trouvés, et que j'ai dit oui. »

Les 6 blocs : étape 1 · étape 2 · étape 3 · jointures entre étapes · fuites du tronc · problèmes de la collaboration Humain + IA.

Périmètre :
| Source | Ce qu'on prend |
|---|---|
| `Prompt Engineering` | tout (séances A à AD, kit, protocole, outils, site, findings) |
| dépôt des outils | la chaîne MRD → Code, plus les skills de rôles PM, PO et parties prenantes |
| dépôt privé des rôles | les rôles (page écosystème et ce qui la nourrit) |

DoD :
1. Les questions sont commitées avant toute lecture des travaux ["formaliser des questions en amont"].
2. Chaque bloc a sa liste de fichiers. Chaque fichier a une citation qui le relie au bloc, et un script vérifie que la citation existe bien.
3. La chaîne MRD → Code et les rôles du dépôt privé y figurent ["je l'ai construite en mai/juin 2026"], ["les rôles sont aussi ici"].
4. L'utilisateur a dit oui au fichier.

Hors séance (séance AF) : la comparaison elle-même.

## Questions de comparaison

Validées par l'utilisateur (« validé »), figées par commit avant toute récupération.

**A. Pour chaque pièce, les mêmes trois questions** (source : « fait quand » du kernel AE) :
1. Ce que tu as dit existe-t-il dans le construit ? → concorde
2. Ce que tu as dit est-il absent du construit ? → manque côté construit
3. Qu'est-ce qui est construit et que tu n'as pas dit ? → manque côté tête

**B. Les pièces à chercher, bloc par bloc** (mots de l'utilisateur, séance AD ; rangement dans les blocs = proposition de l'IA, validée) :

| Bloc | Mots de l'utilisateur (séance AD) |
|---|---|
| Étape 1 | « découper l'horizon en EPIC » · « métrics de references » · « la versionner » · « désambiguiser » · « la chaîne de documents MRD->Code » · « interview/brainstorming » |
| Étape 2 | « le découpage des EPICs en sprints et en tickets » · « Jira » · « data visualisation, des dashboard/whiteboard » · « réunion simulée » · « plusieurs PO » |
| Étape 3 | « un ensemble de producteurs » · « contrats désambiguisé » · « M. Meyer en POO » · « le SRD » |
| Jointures | « PRD et SRD » · « les métrics dans references » · « on donne le go du ticket du jour » |
| Fuites du tronc | « sans fuites » · « le ticket linéagé à l'horizon » · « les scripts CI » · « les mesures qui vont déterminer des heuristiques » |
| Humain + IA | « L'humain et ses défauts » · « L'IA et ses défauts » · « mon attention » · « un set d'axiomes, mécanisable via hook » · « ce qui nécessite désambiguisation » |

En séance AF, chaque pièce passe par les trois questions A ; ce qui n'entre dans aucune pièce est compté en question 3.

## Récupération (fait)

1. Script `recherche_mots_cles.py` (lecture seule, 0 $) : mots-clés des 27 pièces + 41 tags de concepts du vault (35 tags de thème écartés) ; 481 fichiers lus, 5 211 lignes. 31 tags sur 41 introuvables mot pour mot dans le construit.
2. Atelier de tri : 12 agents `claude -p` isolés (Opus + Sonnet par bloc, à l'aveugle), 1 264 paires pièce ↔ fichier jugées sur extraits. Coût réel 5,06 $ (dont 0,06 $ perdu : entrée tronquée par l'encodage, vu par le contrôle). Forme : 0 échec. Accord des 2 modèles : 1 095 / 1 264.
3. Résultat : 378 fichiers retenus (les deux modèles : oui), 188 « ? » (désaccord ou doute). 378 citations sur 378 retrouvées par script dans le fichier réel.
4. Pièces sans aucun travail retenu : « Jira », « plusieurs PO », « réunion simulée », « on donne le go du ticket du jour », « ce qui nécessite désambiguisation ».

Le fichier daté (bloc par bloc, chemins et citations) reste local, non publié : il cite le dépôt privé des rôles.

Erreur corrigée en route : la page Attributs du site (côté « tête ») n'était pas exclue ; elle donnait seule leur « oui » à 5 pièces. Retirée du résultat.
