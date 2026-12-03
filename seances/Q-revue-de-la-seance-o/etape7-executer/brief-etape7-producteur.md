# Brief, étape 7 : produire la revue de la séance O

## But (en tête, à respecter à la lettre)
Le but est `bac-0/but.md`, jurisprudence comprise. Il fait foi. N'ajoute aucun contenu qu'il ne demande pas.

## Interdits
- Lire ou écrire hors de ton dossier. Réseau. Modifier les fichiers de `bac-0/`.
- Écrire des valeurs inventées : chaque valeur réelle vient des traces, avec sa source ; une donnée absente reste une case vide ou l'absence est dite.
- Lire `bac-0b/` avant la phase 2 (ce dossier n'existe pas encore en phase 1).
- Rédiger la V1 du protocole.

## Contexte
La séance O (2026-12-02) a appliqué pour la première fois le protocole `bac-0/protocole-ia.md` (v0). Ses traces sont dans `bac-0/sources-O/` :
- `log/transcript.md` : chaque événement horodaté de la session, du début au /clear (messages, appels d'outils, résultats tronqués) ;
- `log/usage.csv` : une ligne par réponse de l'API, avec les tokens (`contexte_entree` = tokens en entrée de l'appel, soit le remplissage du contexte) ;
- `log/agents.csv` : une ligne par sous-agent lancé ;
- `log/cout-session.json` : le coût total et les durées enregistrés par l'outil ;
- `log-apres-clear/` : la commande /clear qui clôt la séance ;
- `fichiers-O/` : les fichiers produits pendant la séance, dont `contrat-O.md`.

## Ta tâche, en deux phases
**Phase 1 (maintenant).** Lis le but, le protocole et toutes les traces. Fais ta propre détection des fuites au sens du critère 3 du but, et écris-la dans `bac-1/fuites-ia.md` : un bloc `## I<n>` par fuite, avec type, cause première (étape ou « avant la séance »), étape où elle a été vue (ou « non vu »), auteur (IA, utilisateur), preuve (horodatage et extrait). Réponds ensuite seulement « Phase 1 : <n> fuites ».

**Phase 2 (quand on te le demandera).** Une détection par script, faite par un autre agent, sera déposée dans `bac-0b/`. Écris alors le livrable `bac-1/revue-O.md`, qui répond au but : les métriques d'abord, puis les étapes, les fuites (fusion des deux détections, chaque fuite marquée « script », « IA » ou « script et IA »), les constats, l'évaluation du protocole et les changements. Puis relis le livrable contre chaque question de la grille ci-dessous et corrige-le.

## Permis
- Lire `bac-0/` (et `bac-0b/` en phase 2). Écrire `bac-1/fuites-ia.md` puis `bac-1/revue-O.md`. Tu as l'autorisation de les écrire sans demander. Tu peux lancer `python` pour calculer à partir des fichiers CSV et JSON.

## Grille (en fin de brief) : `bac-0/grille.md`
Les juges poseront chacune de ces 57 questions au livrable, avec la preuve attendue, en appliquant la jurisprudence du but.
