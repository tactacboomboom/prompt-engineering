--- KERNEL /goedel · 2026-12-09 · Prompt Engineering ---

[Contexte]
Séance AI close (1 h 24, 62 % de contexte, 2,43 $). Type : Exécution. Les 5 barrières qui bloquaient le tour 1 du SaaS v1 (projet « transformer n'importe quel livre en livre audio ») sont traitées : 3 levées, 2 partielles. Détail : `seances/AI-briser-les-barrieres/2026-12-09-AI-briser-les-barrieres.md`.

[Décisions]
D1 : partir d'ebook2audiobook (Apache 2.0, 20 800 étoiles). — Raison : code lu ; il traite déjà les notes balisées et les tableaux, mieux suivi qu'abogen.
D2 : règles du domaine tranchées par Claude sur sources (Google Play, Apple) : notes, appels, tableaux, figures, listes longues, marges retirés ; renvois réécrits ; chapitres « Chapitre N - Titre ». — Raison : l'utilisateur teste le squelette, pas le domaine.
D3 : 4 pièces au tour 1 : nettoyer le PDF, montrer les retraits au juge avant la synthèse, chapitres d'après la table des matières, synthèse ebook2audiobook. — Raison : aucun outil ne retire marges et notes d'un PDF à plat.

[Contraintes]
C1 : ne poser à l'utilisateur que des questions sur le système, jamais sur le domaine du projet test.
C2 : étape 4 (matrice des sens) : 2 agents neufs de 2 modèles, sans `freins-attendus.md` ni conversation source ; accord de principe donné, coût à chiffrer.

[Action]
Ouvrir la séance AJ avec la phrase de but que l'utilisateur écrit (partir de la v2 proposée : « Transformer un livre PDF libre de droits en livre audio en français, lu en entier et découpé en chapitres comme le livre, qui ne garde que le texte de l'auteur ; je vois ce qui a été retiré avant l'écoute, et c'est moi qui juge le résultat. »), puis lancer les étapes 1 à 8 du SaaS v1.
Fait quand : l'étape 8 est franchie et la liste datée des étapes qui coincent existe.

[Ouvert]
Q1 : « je vois ce qui a été retiré avant l'écoute » : à garder ou non (décision de l'utilisateur).
Q2 : doc officielle ACX illisible (JavaScript), rapport CELA non ouvert ; voix française d'ebook2audiobook non écoutée.
Q3 : ledger AI : violations non évaluées (pool d'heuristiques introuvable dans le projet).
---
