# Étape 2 : questions fusionnées (2026-12-02)

Sources : `etape1-questions-haiku.md` (15 termes, 20 questions) et `etape1-questions-opus.md` (21 termes, 54 questions). Citations vérifiées par script : 36 sur 36 présentes dans `but-QR.md`. Fusion faite par l'IA de séance : doublons réunis, sens gardés ; [H] = Haiku, [O] = Opus. Ordre : les réponses du haut peuvent rendre inutiles celles du bas.

Réponses de l'utilisateur : notées sous chaque question, mot pour mot.

## A. Périmètre
- A1. Le livrable de cette boucle : seulement l'index (compter, titrer, transitions, schéma, note), ou aussi « creuser les conversations pour répondre aux questions sur le protocole », et retrouver le détail brouillon de l'étape 3 ? [O]
  - Réponse : « a. » (seulement l'index : compter, titrer, transitions, schéma, note). Conséquence : A4 et la section H sortent de cette boucle.
- A2. Quelles conversations : toutes, celles qui portent sur le protocole IA, ou celles qui portent sur l'étape 3 ? [O]
  - Réponse : « a » (les 6 dossiers du vault : alterite-protocole-ia, classification-denombrement, lfi-artisanat, mecanisation-du-sens, proprietes-ia-claude-code, steppe-livre-audio).
- A3. Une conversation = un fichier brut, un fil sur un sujet, ou plusieurs sessions réunies ? [H, O]
  - Proposé par l'IA : un dossier = un `raw.md` = une conversation. Pas de réponse : déduit, non confirmé.
- A4. Si « répondre aux questions » est dans le livrable : quelles questions (déjà écrites, à formuler, à venir), posées par qui ? [H, O]

## B. Bloc
- B1. Un bloc = un seul échange question-réponse, ou un groupe d'échanges sur un même sujet ? [H, O]
  - Réponse : « a » (un seul échange : question de l'utilisateur, réponse de l'IA). Conséquence : B2 tombe.
- B2. Si groupe : qu'est-ce qui marque la frontière (changement de sujet, nouvelle question de l'utilisateur, rupture de raisonnement) ? [O]
- B3. Que faire des messages qui ne sont pas des questions (consignes, corrections, collages), et des questions restées sans réponse ? [H, O]
  - Réponse : « a » (tout message de l'utilisateur + la réponse de l'IA = un bloc). Questions sans réponse : non posé, renvoyé aux cas limites (étape 5).
- B4. Une question posée par l'IA ouvre-t-elle un bloc ? [O]
- B5. Compter = un nombre total, ou numéroter chaque bloc pour y renvoyer ? Le compte doit-il être refaisable par un autre (règle explicite) ? [O]
  - Réponse : « a' : pas de ligne mais si on pouvait tant qu'on y est ajouter quand moi je parle et quand l'ia parle comme ça on n'aura pas besoin de le refaire. Donc j'autorise la modif des "raw". » (blocs numérotés, sans numéros de ligne ; marquer qui parle dans les `raw.md`, modification autorisée.)
  - Révisé après deux faits donnés par l'IA (16 notes du vault citent 799 numéros de ligne des `raw.md` ; les `raw.md` sont hors git) : « Bon bah on ne modifie rien alors. Et on fait ce que tu as dit càd noter les lignes ». Décision : `raw.md` intacts ; chaque bloc numéroté avec ses lignes.
  - Proposé par l'IA : deux plages par bloc (« Bloc 3 : toi L120-125, IA L126-184 »). Réponse : « Oui ! »
- B4 : tombe, déduit de B3 (l'IA n'ouvre pas de bloc) ; non contredit au moment de l'écrire.

## C. Titre
- C1. Quelques mots, ou une phrase-résumé ? [H, O]
  - Réponse : « C1. a) » (quelques mots, une étiquette).
- C2. Il résume la question, la réponse, ou la conclusion du bloc ? [H, O]
  - Réponse : « Les deux. En gros on prend les 2 comme un ensemble uni. Et on donne un titre à ce bloc »
- C3. Avec les mots de la conversation, ou le vocabulaire des concepts du vault ? [O]
  - Réponse : « c) » (libre : les mots les plus clairs, quelle qu'en soit la source).

## D. Transition
- D1. Elle dit ce qui a déclenché le bloc suivant, le lien logique entre les deux, ou seulement l'ordre ? [H, O]
  - Réponse : « c » (les deux : ce qui a déclenché le bloc suivant, et le lien logique).
- D2. Obligatoire entre chaque paire de blocs, ou seulement quand le lien n'est pas évident ? [O]
  - Réponse : « a » (partout).
- D3. La forme « ce bloc a amené la réflexion x qui nous a conduit à parler de y » est-elle imposée ou libre ? « C'est un exemple » porte-t-il sur cette phrase ou sur toute la démarche ? [H, O]
  - Réponse : « b » (illustration ; forme libre).
- D4. « Petite » fixe-t-il une longueur maximale ? [O]
  - Réponse : « b » (au plus deux phrases).

## E. Schéma et sommaire
- E1. Texte avec flèches, ou diagramme (Mermaid, canvas Obsidian, image) ? [H, O]
  - L'utilisateur : « Un sorte de sommaire ? ». L'IA montre une liste numérotée (titre, plages toi/IA, transition en dessous). Réponse : « a » (ce format). Conséquence déduite par l'IA : schéma = sommaire, un seul objet (E4, première partie) ; E3 tombe (format montré).
- E2. Strictement linéaire, ou avec retours en arrière et branches ? [O]
  - Réponse : « b » (renvoi visible à côté du titre, ex. `7. Titre (↩ bloc 2)`, en plus de la transition).
- E3. Que contient chaque case : « BLOC k », le titre, ou titre et transition ? [O]
- E4. Le « schéma de tout les tires », le « sommaire » et le « schéma BLOC 1 -> … -> BLOC n » sont-ils un seul objet ? Faut-il aussi un sommaire global de toutes les conversations ? [H, O]
  - Sommaire global : « a » (non, les 6 suffisent).

## Déductions de l'IA, montrées à l'utilisateur, non contredites (pas de « oui » explicite)
- F1, F2 : index = sommaire, avec les plages de lignes. F3 : pas de métadonnées (déduit de G3).
- G1 : note exigée (A1 = a). G2, G4 : une note par conversation, dans son dossier existant du vault.
- G3 : la note contient le sommaire seul : numéro, titre, plages toi/IA, renvoi `↩` éventuel, transition.

## État
Étape 2 finie le 2026-12-02. `but-QR.md` reste inchangé ; ce fichier en est la version suivante (but + réponses).

## F. Index
- F1. Chaque bloc renvoie-t-il à sa position dans le texte brut (lignes, numéro de message) ? [O]
- F2. « Indexation » et « sommairisation » : une seule opération ou deux ? [O]
- F3. Faut-il des métadonnées par conversation (date, longueur, sujet) ? [H]

## G. Note dans le vault
- G1. « On peut en faire une note » : exigé ou facultatif ? [O]
- G2. Une note par conversation, ou une seule pour toutes ? [O]
- G3. Contenu : le schéma seul, ou aussi compte, titres, transitions, liens vers le brut ? [H, O]
- G4. « Son bon dossier de conv » : le dossier existant de chaque conversation, ou un autre ? [H, O]

## H. Rattacher aux concepts (plus tard ?)
- H1. Concepts déjà dans le vault, à créer, ou notions générales ? [H, O]
- H2. Rattacher = des liens dans les notes, ou un repérage ? Qui fouille : l'utilisateur, l'IA, un script ? [O]
- H3. La reprise du protocole : quand, et par qui ? [O]
