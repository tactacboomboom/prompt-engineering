# Brouillon d'architecture (proposé par l'orchestrateur sans protocole : hypothèse, non validé)
~/ateliers/<séance>/  (hors de 00_MES-PROJETS, isolement)
  contrat.json   écrit en premier, source unique
  formats/<nom>.md (forme décrite pour les agents) + formats/<nom>.py (gabarit qui la vérifie)
  etapes/NN-<rôle>/ brief.md (en-tête généré depuis le contrat) ; entree/ (copiée par le lanceur, lecture seule) ; sortie/ (seul endroit où l'agent écrit)
  journal.csv    chaque lancement : étape, coût, OK ou ARRÊT
- Le contrat fixe pour chaque étape : rôle, modèle, outils, entrées (de quelle étape), chemin exact de la sortie, format.
- Un format, un gabarit : la même description sert au brief du producteur et au script qui lit sa sortie.
- Le lanceur atelier.py est le seul à déplacer des fichiers. Avant : vérifie et copie les entrées (précondition). Pendant : écrit l'en-tête du brief (« Tu es dans X. Tes entrées : … Écris exactement sortie/Y au format F. »). Après : fichier attendu manquant ou hors gabarit = la chaîne s'arrête (postcondition).
- Les agents ne se voient pas ; ils ne communiquent que par les sorties déclarées dans le contrat.
- Le contrat cite horizon/<date>.md comme source unique d'exigences.
- atelier.py rapatrier copie seulement les sorties déclarées dans seances/<séance>/, après contrôle des fuites.
- SOLID : S une étape un rôle ; O ajouter une étape = une ligne au contrat ; L un gabarit se remplace ; I chaque agent ne voit que ses entrées ; D les étapes dépendent des formats, pas l'une de l'autre.
