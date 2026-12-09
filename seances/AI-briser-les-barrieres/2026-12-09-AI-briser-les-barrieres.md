# Séance AI — briser les barrières avant le tour 1 (préparée le 2026-12-09)

Micro but : `micro/2026-12-09-AI.md` (mots de l'utilisateur). À faire passer par la porte en début de séance.
Projet du tour 1 : « transformer n'importe quel livre en livre audio » (voir `seances/AH-tour-1-livre-audio/`).

## Déroulé voulu par l'utilisateur
1. Écrire ce qu'on attend et les barrières à briser (ce fichier, écrit **avant** le travail).
2. Faire le travail.
3. Comparer : le travail a-t-il levé nos interrogations ? (tableau en bas, rempli **après**)
4. Rédiger une première version de l'horizon, sans la faire passer dans quoi que ce soit (rentabiliser la contamination).
5. Clôturer, puis lancer le premier tour sans le repousser encore.

## Barrières à briser et attentes (écrites avant le travail)

| # | Barrière | Ce qu'on attend en sortie | Comment |
|---|---|---|---|
| B1 | Les éléments difficiles du PDF n'ont pas de règle : notes de bas de page, appels de note (xxx¹), exposants (x²), titres de chapitres, tableaux, schémas, images, liens, en-têtes et pieds de page, « et autres ». | Une liste « élément → ce que font les pros (lire / retirer / PDF compagnon) », chaque ligne sourcée. | Lire 3 docs : aide officielle ACX, Google Play (narration automatique), rapport CELA. |
| B2 | On ne sait pas s'il faut construire ou partir d'un outil existant. | Un dépôt de départ choisi, avec ses raisons. | `/repo-audit` sur ebook2audiobook et abogen. |
| B3 | On ne sait pas si l'outil retenu traite les éléments de B1. | Pour le dépôt retenu : « élément → ce que fait son code », avec fichier et ligne ou ticket. | Lecture ciblée du code qui lit le PDF et des tickets ouverts. |
| B4 | PDF texte + voix française (frein 2 tranché) : supportés ou non ? | Oui / non, avec la preuve. | Pendant B2 et B3. |
| B5 | Pas de vrai dépôt pour le projet (étape 1 du SaaS v1 bloquée). | Décision : un dépôt réel (ex. fork du dépôt retenu) ou la simulation, avec l'écart noté. | Découle de B2. |

Hors de ce travail (ne pas mélanger) : la matrice des sens de l'étape 4 reste produite par 2 agents neufs, de 2 modèles, qui ne voient ni `freins-attendus.md` ni la conversation source. L'utilisateur a donné son accord sur le principe le 2026-12-09 ; le coût reste à chiffrer avant de lancer.

## Garde-fous de `/repo-audit` dans ce projet
- Le résumé brut que le skill écrit dans `findings.md` va ici, dans `seances/AI-briser-les-barrieres/`. `findings.md` est réservé aux leçons.
- Les rapports HTML vont dans ce dossier, pas à la racine.
- Pas de sous-agent : tout tourne dans le fil. Annoncer le % de contexte à chaque étape.

## Point d'arrêt
B1 à B5 ont chacune une réponse (même « non trouvé »), puis le tableau ci-dessous est rempli.

## Résultats du travail (2026-12-09, même séance)

Note : la séance s'est faite dans le fil du daily, pas dans une séance suivante. `/repo-audit` n'a pas produit ses rapports HTML : la collecte s'est faite par clone et lecture directe du code (plus près de la question B3). L'agent de lecture web a été refusé (pas d'accord sur les sous-agents) : les docs officielles ont été lues via les résumés de recherche, pas en entier.

### B1 — ce que font les pros, et la règle retenue pour le tour 1
Règle de fond, mots de l'utilisateur (frein 4) : « ce que l'auteur à écrit dans le texte ». Claude tranche le reste sur sources (l'utilisateur ne veut pas apprendre le domaine).

| Élément | Pratique des pros (source) | Règle tour 1 |
|---|---|---|
| Notes de bas de page / de fin | Google Play (narration auto) : exclues par défaut. Accessible Publishing : enregistrées, mais sautables. | Retirées |
| Appels de note (xxx¹, [1]) | Google Play : exclus par défaut. | Retirés |
| Exposants mathématiques (x², H₂O) | abogen #224 : retirer les chiffres par défaut casse F1, H2O. | Gardés ; seul un appel de note identifié est retiré |
| Titres de chapitres | Accessible Publishing, Apple : lus, fidèles au livre imprimé, dans l'ordre de la table des matières. | Lus, puis une pause |
| Tableaux | Google Play : exclus par défaut. KDP, ebook2audiobook : lus ligne par ligne. | Retirés (comme Google) |
| Images, schémas, texte des figures | Google Play : exclus. ACX, Apple : PDF compagnon. | Retirés ; le PDF d'origine sert de compagnon |
| Liens, URL | CMOS : supprimés, ou remplacés par le nom du site. | Nom du site, ou supprimés |
| En-têtes, pieds de page, numéros, sauts de page | Google Play : sauts de page exclus. Utilisateur : marges haut et bas supprimées. | Retirés |
| Table des matières, index, bibliographie | ebook2audiobook les saute (EPUB balisé). | Retirés |

### B2 / B3 / B4 — les deux dépôts, lus dans le code
| | ebook2audiobook (v26.12.6, Apache 2.0) | abogen (v1.3.1, MIT) |
|---|---|---|
| Lecture du PDF | PyMuPDF, page par page en XHTML ; OCR si la page n'est qu'une image (`lib/core.py:1271`) | PyMuPDF, texte brut page par page (`book_parser.py:136`) |
| Numéros de page | non trouvé dans le chemin PDF | retirés par regex (`book_parser.py:20-24`) |
| En-têtes / pieds de page répétés | **non traités** | **non traités** |
| Notes | retirées si balisées ou liées par href (`lib/core.py:1782`) : marche pour l'EPUB, **pas pour un PDF à plat** | seulement les `[n]` ; tickets ouverts #112, #162 |
| Tableaux | lus ligne par ligne « en-tête : cellule » (`lib/core.py:2153`) | non traités |
| Français | oui (`fra`, plusieurs moteurs) | oui (Kokoro, langue `f`) ; nombre de voix non vérifié |
| Activité | 20 800 étoiles, dernier commit 2026-12-07 | 6 300 étoiles, dernier commit 2026-12-06 |

Choix : **ebook2audiobook**, plus robuste, mieux suivi, déjà doté de la lecture des notes et des tableaux. Le trou commun aux deux outils, c'est le frein 4 lui-même : enlever les marges et les notes **d'un PDF**.

Correction (relevée par l'utilisateur) : « une seule pièce à construire » était faux. Google Play montre chaque exclusion à un humain qui peut la remettre, et structure l'audio par la table des matières. Pièces du tour 1 : (1) nettoyer le PDF ; (2) montrer au juge ce qui a été retiré, avant la synthèse ; (3) découper en chapitres depuis la table des matières (qui peut manquer) ; (4) synthèse par ebook2audiobook (installation non testée).

Limite de lecture : les docs de Google Play, Apple, ACX et Accessible Publishing ont été lues **via des résumés de recherche**, pas en entier. Doc officielle ACX sur le PDF compagnon : non trouvée. Rapport CELA : non ouvert.

### Lecture complète (1 agent web, accord de l'utilisateur, ~30 k tokens)
- Google Play (14187205, 14189377) : « Edit or remove references to charts, diagrams, tables, and long lists » → les renvois du texte vers un élément retiré doivent être réécrits. Préfaces et postfaces : « Provide the writer's name at the start of the section ». Listes longues traitées comme les tableaux. En-têtes, pieds de page et numéros de page : rien (Google part de livres électroniques, pas de PDF à plat). Chaque exclusion apparaît barrée et peut être remise à la main.
- Apple (Audiobooks Formatting Guidelines 1.3.2) : chapitres fidèles au livre imprimé, sous la forme « Chapter 1 - From the Beginning » ; livrets PDF fidèles à l'audio ; une narration par IA doit être signalée (sans objet ici).
- ACX : page rendue en JavaScript, illisible. Contenu inconnu.

Pièces du tour 1 (version finale de la séance) : (1) nettoyer le PDF (marges, notes, appels, tableaux, figures, listes longues) et réécrire les renvois ; (2) montrer au juge ce qui est retiré ou réécrit, avant la synthèse ; (3) chapitres d'après la table des matières, « Chapitre N - Titre », auteur annoncé en tête des préfaces ; (4) synthèse par ebook2audiobook en français.

### B5 — dépôt réel
Décision proposée : un dépôt neuf qui ne contient que le nettoyage du PDF et appelle ebook2audiobook tel quel (pas de fork : on ne maintient pas 64 000 lignes).

## Comparaison

| # | Attente | Obtenu | Levée ? | Ce qui reste |
|---|---|---|---|---|
| B1 | Liste élément → pratique des pros, sourcée | Tableau de 9 éléments avec la règle du tour 1 | oui | Doc ACX officielle et rapport CELA lus en résumé seulement |
| B2 | Un dépôt choisi | ebook2audiobook | oui | Installation pas testée |
| B3 | Ce que fait le code, avec preuve | Fichier et ligne pour chaque élément | oui | — |
| B4 | PDF texte + français : oui ou non | Oui dans les deux | partiel | Qualité de la voix française pas écoutée |
| B5 | Dépôt réel ou simulation | Dépôt neuf (nettoyage) + ebook2audiobook | partiel | Dépôt à créer au tour 1 |

## Pistes déjà trouvées le 2026-12-09 (à vérifier, non lues en profondeur)
- Dépôts : ebook2audiobook (20 800 étoiles, Apache 2.0, actif), abogen (6 300, MIT, PDF + sous-titres), audiblez (9 000, MIT), epub_to_audiobook (2 100, MIT).
- PDF compagnon : fichier livré avec le livre audio, qui contient ce qui se voit mais ne s'entend pas (images, tableaux, cartes, parfois notes et liens).
- Sources secondaires : TCK Publishing, Scribecount, CMOS Shop Talk, Humber/AccessiblePublishing.ca, Google Play Books, Amazon KDP.
