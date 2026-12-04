# Architecture (répond à bac-0/demande-precisee.md, brouillon corrigé selon bac-0/critique.md)

Notation : chaque élément porte entre crochets ce qui le justifie, soit un principe gardé (bac-0/principes-gardes.md, lignes GARDE seulement), soit un point de la demande précisée [Q<n>]. McIlroy et Brooks sont en DÉSACCORD et ne justifient rien ici.

Avertissements sur les entrées :
- bac-0/protocole-ia.md, cité comme méthode, est absent de bac-0/. Seule la consigne du brief a été appliquée.
- bac-0/erreur.md, cité pour la section « Pannes évitées », est absent de bac-0/. Les fautes reprises sont celles que bac-0/demande-precisee.md attribue à la séance T [Q7] [Q8] [Q22].
- Les points FINALE ne sont pas tranchés. Chaque fois qu'un élément en dépend, les deux sens sont donnés.

## 1. Emplacements

Schéma (description de dossiers, ce n'est pas du code) :

    <racine>/<séance>/                 [Whitworth] [Q14 : emplacement à trancher]
      norme-nommage.md                 [Whitworth] [Q22]
      contrat.json                     [Parnas] [Meyer] [Q13] [Q21]
      formats/<nom>.md                 [Honoré Blanc] [Pont des deux maçons]
      etapes/NN-<rôle>/                [Parnas] [Q16]
        brief.md                       [Parnas] [Conway]
        entree/                        [Parnas] [Meyer]
        sortie/                        [Parnas] [Q16]
      journal.csv                      [Mars Climate Orbiter] [Q15] [Q19]
      atelier.py   (lanceur)           [Meyer] [Mars Climate Orbiter] [Q13]
      verifier.py  (vérificateur unique) [Honoré Blanc] [Mars Climate Orbiter]

1.1 **Racine de séance unique.** Elle contient la norme, le contrat et les formats, communs à toutes les étapes de la séance [Whitworth]. Son emplacement sur le disque n'est pas fixé : il dépend de ce que l'architecture accueille, soit le travail sur le protocole IA, soit tous les projets futurs du portfolio. C'est à l'utilisateur de trancher [Q14].

1.2 **`norme-nommage.md`, écrite une fois à la racine.** C'est la seule norme de nommage, commune à tous les agents et à tous les dossiers [Whitworth]. Règle : le nom d'un fichier dit son contenu réel, la séance et l'étape qui l'a produit. Un nom trompeur fait partie des fautes à éviter [Q22] [Q8].

1.3 **`contrat.json`, écrit en premier, source unique.** Aucune étape n'est lancée avant qu'il soit fixé [Parnas] [Q13]. C'est le contrat commun qui fixe d'avance les noms et les formats [Q21] [Whitworth].

1.4 **`formats/<nom>.md`, une seule source par format.** Chaque fichier contient un bloc structuré qui décrit la forme attendue. Cette même description sert au brief du producteur et à la vérification de sa sortie [Honoré Blanc] [Pont des deux maçons]. Il n'y a pas de `formats/<nom>.py` écrit à la main à côté : deux descriptions d'un même format peuvent diverger [Honoré Blanc] [Eli Whitney].

1.5 **`verifier.py`, un seul vérificateur générique.** Il lit `formats/<nom>.md` au lieu d'en garder une copie. Il juge si un fichier respecte son format [Honoré Blanc] [Mars Climate Orbiter].

1.6 **`etapes/NN-<rôle>/`, un dossier par étape.** Les fichiers d'entrée et de sortie de l'étape sont nommés et fixés avant son lancement [Parnas] :
- `brief.md` : son en-tête est généré depuis le contrat [Parnas] [Conway] ;
- `entree/` : rempli seulement par le lanceur, et l'agent ne fait que le lire [Parnas] [Meyer] ;
- `sortie/` : le seul endroit où l'agent a le droit d'écrire [Parnas] [Q16].

1.7 **`journal.csv`, une ligne par lancement.** Colonnes : étape, chemin de la sortie attendue, chemin réellement écrit, OK ou ARRÊT, motif de l'arrêt (fichier manquant, hors format, nom hors norme, fuite). Le journal rend les fautes détectables [Mars Climate Orbiter] [Q15]. Il répond à « on ne sait pas dans quel dossier ni dans quel fichier ils écrivent » [Q19].

## 2. Le contrat

2.1 **Pour chaque étape, le contrat fixe :**
- le rôle [Parnas] ;
- les entrées, chacune donnée par son chemin exact et son format, et non par « l'étape d'où elle vient » [Conway] [Pont des deux maçons] ;
- le chemin exact de la sortie [Parnas] [Conway] [Q16] ;
- le format de la sortie [Pont des deux maçons] [Honoré Blanc] ;
- les outils, c'est-à-dire la liste de ce que l'agent a le droit de toucher, et rien d'autre [Parnas].

2.2 **Un rôle = un format de sortie.** Le format est lié au rôle, pas à l'étape. Deux étapes du même rôle produisent donc des sorties interchangeables [Eli Whitney] [Honoré Blanc].

2.3 **Seul canal entre agents : les fichiers déclarés dans le contrat.** Les agents ne se voient pas. Ils ne retrouvent le travail des autres que par les sorties déclarées [Conway] [Q21].

## 3. Le lanceur `atelier.py` et ses contrôles

3.1 **Le lanceur est le seul à déplacer des fichiers** entre les étapes [Meyer] [Conway].

3.2 **Vérification du contrat, avant tout lancement.** Aucune étape ne démarre si l'un de ces contrôles échoue :
- chaque format cité dans le contrat existe dans `formats/` [Pont des deux maçons] ;
- chaque entrée d'une étape correspond à une sortie déclarée plus haut, avec le même chemin et le même format [Mars Climate Orbiter] ;
- chaque chemin déclaré respecte `norme-nommage.md` [Whitworth].

3.3 **Précondition de chaque étape.** Le lanceur vérifie que chaque entrée existe et respecte son format (avec `verifier.py`), puis la copie dans `entree/`. Sinon : ARRÊT, noté au journal [Meyer] [Mars Climate Orbiter].

3.4 **Génération de l'en-tête du brief** depuis le contrat : « Tu es dans X. Tes entrées : … Écris exactement sortie/Y au format F. » [Parnas] [Conway].

3.5 **Postcondition de chaque étape.** C'est un passage entre deux agents, donc il est contrôlé avant que l'étape suivante lise quoi que ce soit [Mars Climate Orbiter] :
- le fichier attendu existe au chemin exact [Meyer] [Q16] ;
- il respecte son format (avec `verifier.py`) [Honoré Blanc] ;
- son nom respecte la norme [Whitworth] ;
- aucun fichier n'a été créé ni modifié hors de `etapes/NN-<rôle>/sortie/` (contrôle des fuites) [Parnas] [Q16].
Le moindre échec donne ARRÊT de la chaîne, avec le motif noté au journal [Meyer] [Q22].

3.6 **Comment tenir la limite « il ne voit ni ne touche rien d'autre » [Parnas] : FINALE [Q15].** Le contrôle des fuites de 3.5 (détection) est présent dans les deux cas, comme le demande la critique (E11). Il reste à choisir entre :
- un verrou déterministe (droits ou hook qui empêchent l'agent d'écrire ou de lire hors de son dossier) en plus de la détection ;
- la détection seule.

3.7 **Rapatriement.** On ne copie que les sorties déclarées dans le contrat, et elles ont déjà passé le contrôle des fuites à chaque étape [Parnas] [Q16]. La destination n'est pas fixée tant que [Q14] n'est pas tranché.

## 4. SOLID appliqué aux agents, dossiers et rôles [Q17]

- **S** : une étape = un rôle = un dossier [Parnas].
- **O** : ajouter une étape = ajouter une entrée au contrat, sans toucher aux étapes existantes [Parnas] [Conway].
- **L** : un agent d'un rôle peut être remplacé par un autre agent du même rôle sans rien changer d'autre, parce que le format de sortie reste le même. Le format ne change pas, c'est l'agent qui se remplace [Eli Whitney].
- **I** : chaque agent ne voit que ses entrées et n'a que ses outils [Parnas].
- **D** : les étapes dépendent des formats, pas l'une de l'autre [Conway] [Pont des deux maçons].

## 5. Éléments du brouillon retirés

- « hors de 00_MES-PROJETS » : aucun principe ne justifie cet emplacement, qui dépend de [Q14].
- « modèle » dans le contrat : aucun principe ni aucun Q ne le justifie (critique E6).
- « coût » dans le journal : aucun principe ni aucun Q ne le justifie (critique E5).
- « le contrat cite horizon/<date>.md comme source unique d'exigences » : non justifié, et cela écarte l'intention du jour, que la demande met au même rang [Q4].
- destination `seances/<séance>/` : elle dépend de [Q14].

## 6. Points FINALE laissés à l'utilisateur

- [Q10] Reprendre l'existant pour le corriger, ou recommencer à zéro.
- [Q14] Ce que l'architecture accueille : le travail sur le protocole IA, ou tous les projets futurs du portfolio. Cela fixe l'emplacement de la racine (1.1) et la destination du rapatriement (3.7).
- [Q15] Verrou déterministe en plus de la détection, ou détection seule (3.6).
- [Q20] Qui lit le journal pour savoir où les agents ont écrit : l'utilisateur seul, ou l'utilisateur et l'IA principale ensemble (1.7).

## Pannes évitées

(bac-0/erreur.md est absent. Les fautes ci-dessous sont celles de la séance T décrites dans bac-0/demande-precisee.md.)

| Faute de la séance T | Élément qui la rend impossible |
|---|---|
| Un agent a écrit au mauvais endroit [Q7] [Q8] | Le chemin exact de la sortie est fixé dans le contrat (2.1) et rappelé dans l'en-tête du brief (3.4). La postcondition (3.5) arrête la chaîne si le fichier n'est pas au chemin exact ou si quoi que ce soit a été écrit hors de `sortie/`. **Limite :** avec le verrou (3.6, premier sens de [Q15]), écrire ailleurs devient impossible. Avec la détection seule, l'écriture reste possible, mais il devient impossible qu'elle passe inaperçue ou que la chaîne continue après. |
| Briefs et scripts produits sans format commun, donc les scripts ne lisaient pas la sortie [Q8] [Q22] | Il y a une seule source par format (1.4). Le brief du producteur et `verifier.py` lisent cette même source (1.5, 3.4), et un rôle a un seul format (2.2). La vérification du contrat (3.2) empêche tout lancement tant qu'un format cité est absent, ou si une entrée ne correspond à aucune sortie déclarée en amont avec le même format. |
| Noms de fichiers sources trompeurs (par exemple `findings-depuis-P.md` qui contenait S) [Q8] [Q22] | `norme-nommage.md` impose que le nom dise le contenu réel, la séance et l'étape d'origine (1.2). Le lanceur vérifie tous les chemins du contrat avant tout lancement (3.2), puis chaque sortie produite (3.5). Un nom hors norme donne ARRÊT. |
| La chaîne continue après une sortie manquante [Q22] | La postcondition (3.5) et la précondition de l'étape suivante (3.3) donnent ARRÊT dès qu'un fichier attendu manque. Le motif est noté au journal (1.7). |
