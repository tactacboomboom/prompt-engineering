# Brief, étape 7 : détection des fuites par script

## Contexte
Une séance de travail (la séance O, 2026-12-02) a appliqué pour la première fois un protocole de travail avec des agents IA : `bac-0/protocole-ia.md`. Ses traces sont dans `bac-0/sources-O/` :
- `log/transcript.md` : chaque événement horodaté de la session, du début au /clear (messages, appels d'outils, résultats tronqués) ;
- `log/usage.csv` : une ligne par réponse de l'API, avec les tokens (`contexte_entree` = tokens en entrée de l'appel) ;
- `log/agents.csv` : une ligne par sous-agent lancé ;
- `log/cout-session.json` : le coût total enregistré par l'outil ;
- `log-apres-clear/` : la commande /clear qui clôt la séance ;
- `fichiers-O/` : les fichiers produits pendant la séance, dont `contrat-O.md`.
Le but `bac-0/but.md` définit une fuite (critère 3).

## Ta tâche
Écris un script Python, `bac-1/detect_fuites.py`, qui détecte mécaniquement dans ces traces les fuites au sens du but : écarts au protocole, informations sorties de leur cadre, pertes de contexte, dépassements de coût, et écarts qu'aucune règle écrite ne couvre. Choisis toi-même les règles vérifiables par motif ou par calcul (seuils, comptes, mots, ordre des événements), en t'appuyant sur le texte du protocole et du contrat. Chaque règle du script cite la phrase du protocole ou du contrat qu'elle vérifie, ou dit « sans règle ».
Lance le script : il écrit `bac-1/fuites-script.md`. Le fichier de sortie est produit uniquement par le script, jamais à la main.

## Permis
- Lire les fichiers de `bac-0/`.
- Écrire `bac-1/detect_fuites.py` et le lancer avec `python` depuis la racine de ton dossier. Tu as l'autorisation d'écrire et de lancer sans demander.

## Interdit
- Lire ou écrire hors de ton dossier. Réseau. Modifier les fichiers de `bac-0/`.
- Écrire des détections à la main dans `fuites-script.md`.

## Format de sortie du script
Markdown, un bloc par détection, triés par type :

    ## S<n>
    Type : écart au protocole | information sortie de son cadre | perte de contexte | dépassement de coût | sans règle
    Règle vérifiée : « <phrase du protocole ou du contrat> » | sans règle
    Où : <horodatage ou fichier>
    Preuve : <extrait des traces, 300 caractères au plus>

Puis une ligne `Total : <n> détections, <m> règles vérifiées.`

## Sortie
Ta réponse finale : seulement la ligne « Total ».
