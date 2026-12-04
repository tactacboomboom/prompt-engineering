# Plan : trier les 55 heuristiques sur des cas réels (proposé le 2026-12-03, non validé)

Origine : après la séance S, l'utilisateur se demande si le rapport `seances/Q-revue-de-la-seance-o/etape7-executer/revue-O.md` (confirmé comme « le rapport de 600 lignes ») « vaut de l'or ou ne sert strictement à rien ». Consigne de l'utilisateur : « rien in line », une équipe, des prompts non ambigus, des scripts qui calculent ; ensuite on décide du process. Le cycle 6 (onglet « 3 Heuristiques ») est suspendu en attendant ce tri.

## Avis donné avant le plan
- Valeur prouvée : le diagnostic (partie 5 du rapport) ; des heuristiques déjà confirmées par les séances suivantes : clôture à 100 % de contexte en P → « Seuil de contexte bloquant » ; but remplacé en P → « Brief fidèle au but » ; status bar demandée deux fois en S → « Relevés de mesure écrits par script » ; rapport deviné en S → « Paroles de l'utilisateur inscrites mot pour mot ». « Clôture décidée par l'utilisateur » et « Noms en clair » sont déjà dans la mémoire.
- Valeur douteuse : beaucoup des 55 ne concernent que le protocole lourd en 11 étapes, que les cycles courts de S n'utilisent pas ; coût de O : 18 $ et près de 9 h.
- Bilan : du minerai brut, non trié. Ne pas publier les 55 avant le tri.

## But
Pour chaque erreur réelle relevée dans les séances P, R et S, trouver quelle heuristique du rapport l'aurait évitée, ou « aucune ». On en tire le nombre d'heuristiques qui ont servi au moins une fois.
Point de rigueur : le rapport a été écrit pendant Q, après P. Les erreurs de P étaient peut-être connues de son auteur ; seules R et S sont des cas vraiment neufs, comptés à part.

## L'équipe
| # | Rôle | Qui | Lit | Écrit |
|---|---|---|---|---|
| 1 | Découpe des heuristiques | script `extraire_ph.py` | `revue-O.md` | `ph.jsonl` (55 lignes : numéro, titre, texte, étape) ; s'arrête s'il n'en trouve pas exactement 55 |
| 2 | Relevé des erreurs | agent, Sonnet | sources P, R, S (liste fermée) | `erreurs.md` |
| 3 | Contrôle des citations | script `verif_citations.py` | `erreurs.md` + sources | refuse toute citation qui n'est pas trouvée mot pour mot |
| 4 | Appariement A | agent, Opus | `erreurs.md` + `ph.jsonl` | `appariement-A.md` |
| 5 | Appariement B, à l'aveugle | agent, Opus, qui ne voit pas A | les mêmes fichiers | `appariement-B.md` |
| 6 | Bilan | script `bilan.py` | A + B | accords et désaccords ; heuristiques qui ont servi (P à part, R+S à part) ; erreurs sans heuristique, candidates à de nouvelles règles |
| 7 | Arbitrage | l'utilisateur | les désaccords seulement | ses décisions |

Deux appariements Opus, parce que Haiku juge trop gentiment (constaté en O). Deux producteurs indépendants comparés par un script, au lieu d'un producteur suivi d'un juge : plus objectif, pour le même prix.
Isolement (appris en P) : chaque agent tourne en `claude -p --disable-slash-commands` dans un dossier hors de `00_MES-PROJETS`, qui ne contient que son brief et ses entrées. Seul l'orchestrateur touche au projet.
Sources fermées de l'agent 2 : `findings.md` (de la section « Séance P » à la fin), `seances/P-revue-de-la-seance-o/2026-12-03-P-bilan.md`, `seances/P-revue-de-la-seance-o/verif-cloture-2026-12-03.md`, `seances/R-protocole-en-ligne/verif-cloture-S.md`, `seances/R-protocole-en-ligne/cycle-*/but.md`.

## Prompt 2 — relevé des erreurs
```
Rôle : tu relèves des erreurs. Tu ne juges pas, tu ne proposes rien.
Entrée : les fichiers du dossier sources/ et rien d'autre.
Une erreur = un écart que le texte nomme lui-même comme raté, oubli,
erreur, fausse alerte, écart, ou comme une chose faite contre une règle
ou une demande. N'en déduis aucune : si le texte ne la nomme pas, elle
n'existe pas.
Pour chaque erreur, écris dans erreurs.md un bloc :
  ## E<n>
  séance : P | R | S   (celle où l'erreur a eu lieu, selon le texte)
  source : <nom du fichier>
  citation : "<phrase copiée mot pour mot, 30 mots maximum>"
  erreur : <une phrase, tes mots, sans cause ni remède>
Une phrase source qui contient deux erreurs donne deux blocs.
Si la séance n'est pas dite dans le texte, écris « séance : inconnue ».
Rien d'autre dans le fichier.
```

## Prompts 4 et 5 — appariement (même texte pour A et B)
```
Rôle : pour chaque erreur de erreurs.md, dis quelle heuristique de
ph.jsonl l'aurait évitée si elle avait été appliquée.
« Aurait évitée » = le texte de l'heuristique, appliqué à la lettre,
rend l'erreur impossible ou la fait arrêter avant qu'elle ait lieu.
Une heuristique qui parle seulement du même sujet ne compte pas.
Pour chaque erreur, écris dans appariement.md une ligne :
  E<n> | PH-<k>[,PH-<j>] ou AUCUNE | "<extrait de l'heuristique, mot
  pour mot, 25 mots max>" | <une phrase : pourquoi l'erreur devient
  impossible>
AUCUNE n'a pas d'extrait. Au plus 3 heuristiques par erreur.
Traite toutes les erreurs, dans l'ordre, une ligne chacune.
Rien d'autre dans le fichier.
```

## Coût et durée
- Environ 3 agents × (45 000 de coût fixe + 30 000 de lecture), soit environ 225 000 tokens : environ 1 à 2 $ (P : 0,72 $ pour 2 agents).
- 3 scripts courts à écrire et à essayer sur un cas connu avant le lancement.

## À trancher par l'utilisateur
1. L'équipe et les deux prompts : oui, ou à corriger ?
2. Compter P avec R et S, ou seulement à part (proposé) ?
3. Lancer à la prochaine séance, dans un nouveau dossier de séance (ce qui règle aussi la question ouverte Q1 du kernel T) ?
