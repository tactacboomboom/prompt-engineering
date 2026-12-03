--- KERNEL /goedel · 2026-12-03 · Prompt Engineering ---

[Contexte]
Séance Q close à 96 % de contexte (KR-MISS) : protocole IA v0 appliqué de bout en bout à la revue de O, via des agents isolés (`claude -p` dans `~/ateliers/Q-*`). Coût ≈ 34 $ (agents 21,88 $). État complet : `seances/Q-revue-de-la-seance-o/contrat-Q.md`, `LISEZMOI.md`, `etape10-boucler/rapport.md`.

[Décisions]
D1 : étapes 6 à 10 déléguées à l'IA — Raison : utilisateur épuisé (« termine toutes les étapes sans moi »).
D2 : séance R = construire une carte visuelle (page, pas du texte) des idées de fond — Raison : « trop complexe pour un cerveau humain ».

[Contraintes]
C1 : `revue-O.md` reçoit 49 oui sur 57, mais il est illisible pour l'humain. C'est la fuite d'intention (Goodhart, T3), et seul le réel l'a vue.
C2 : `detect_fuites.py` et `fuites-script.md` contiennent des données privées. Ils restent hors de git.

[Action]
Ouvrir R par son contrat. Contenu de la carte, à faire valider par l'utilisateur avant de dessiner :
- les fonctions de l'IA orchestratrice (rédiger, produire, juger, attaquer, trancher, vérifier, outils) ;
- 5 fuites, chacune avec son exemple de Q : intention (revue-O) ; conversation toi⇄IA (arbitrages et rapport faits en direct) ; mots des briefs (marqueur « […+N car.] », 2 faux au tirage) ; entrée, réglée par l'atelier (seul verrou sur ce qui entre) ; exécution ;
- la fractale des briefs, le trilemme d'Agrippa, les cas de base (script, tirage, erreur semée, humain) ;
- ce qui n'a pas été fait (liste d'attendus).

[Ouvert]
Q1 : la V1 du protocole (mode léger ou complet, 5 questions au plus pour l'humain, ajouts du brief listés, attaque du brief) a été proposée dans le chat, mais ni enregistrée ni validée.
Q2 : protocole ou « foncer » avec un juge final ? La décision de l'utilisateur est en attente.
Q3 : passe heuristiques non faite (violations : non évaluées).
---
