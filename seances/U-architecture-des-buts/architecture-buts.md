# Architecture des buts (version 3, correction E16 des deux juges appliquée)

## Ce qu'est un fichier de but
- Le but est enregistré dans un fichier pour qu'il ne se perde pas [Q1]
- Le fichier du but est l'objet que l'utilisateur manipule au quotidien [Q5]
- Un fichier de but contient le texte brut de l'utilisateur, sans aucun ajout, ni structure, ni découpage [Q12]

## Deux niveaux, deux rangements
- Le but est rangé en deux niveaux séparés, chaque niveau dans ses propres fichiers [Q6]
- Attracteur global : le texte de l'horizon entier tel quel, rangé dans `horizon/` comme dans l'existant [Q7]
- Micro but : l'intention du jour qui permet de ship aujourd'hui, rangé dans un dossier distinct `micro/` [Q8]
- Les deux dossiers sont la structure de rangement des fichiers de buts, côte à côte à la racine de l'atelier [Q16]
- Les fichiers de `horizon/` changent rarement, ceux de `micro/` changent souvent ["Celles du jour bougent vite. L'attracteur global bougent lentement."]

## Versionnage
- Chaque version est un fichier daté distinct, `AAAA-MM-JJ.md`, dans le dossier de son niveau ; c'est une décision de cette architecture ["Mais le versionner, le mettre en évidence rapidement."]
- Le versionnage repose sur l'arborescence des dossiers et la convention de nommage des fichiers `AAAA-MM-JJ.md` ["Je veux une architecture qui permet le versionnage."]
- L'architecture fixe la structure où les versions sont rangées et la règle qui les fait naître : une nouvelle version d'horizon quand l'utilisateur redonne son but en ses mots, une nouvelle version de micro but chaque jour de travail [Q14]

## Mise en évidence et accès
- Le but courant se voit d'un coup d'œil par son nom : la date la plus récente de chaque dossier fait foi ["le mettre en évidence rapidement."]
- Le fichier qui fait foi se localise sans chercher (dernier fichier daté de `horizon/` ou de `micro/`), une ancienne version se retrouve par sa date et un passage précis par recherche dans les fichiers [Q4]

## Repères et sommaire
- Aucune navigation n'est ajoutée à l'intérieur d'un fichier de but : tout repère reste hors du texte de l'utilisateur ["Je veux le but pur avec 100% de mes mots."]
- Un emplacement hors des fichiers de but est prévu pour un sommaire et un index séparé, aux repères communs à l'utilisateur et à l'agent, rempli plus tard [Q13]

## Place dans l'atelier
- L'archi de l'atelier couvre l'organisation des dossiers et des étapes de chaque séance (racine, contrat, formats, étapes, lanceur, journal) ; la source de l'atelier ne fixe aucune place aux dossiers de buts et ne dit pas d'où part une séance [Q15]
- Chaque séance a une racine unique qui contient `norme-nommage.md`, `contrat.json` et `formats/<nom>.md`, communs à toutes ses étapes, plus `journal.csv`, le lanceur `atelier.py` et le vérificateur `verifier.py` ; l'emplacement de cette racine sur le disque n'est pas encore fixé ["En fait, il nous faut l'archi de l'atelier, l'archi des buts également."]
- Chaque étape a son dossier `etapes/NN-<rôle>/` avec `brief.md`, `entree/` (rempli par le lanceur, seulement lu par l'agent) et `sortie/` (seul endroit où l'agent écrit) ; le contrat fixe pour chaque étape son rôle, ses entrées, le chemin et le format de sa sortie ["En fait, il nous faut l'archi de l'atelier, l'archi des buts également."]
- Le lanceur est le seul à déplacer des fichiers entre étapes ; il vérifie le contrat avant tout lancement, puis chaque entrée et chaque sortie, et arrête la chaîne au moindre échec, noté au journal ["En fait, il nous faut l'archi de l'atelier, l'archi des buts également."]
- `horizon/` et `micro/` sont à la racine de l'atelier : la source de l'atelier ne leur fixe aucune place dans la racine de séance ni dans les étapes, et elle a retiré la règle où le contrat citait `horizon/<date>.md` comme source unique d'exigences, parce qu'elle écartait l'intention du jour ["En fait, il nous faut l'archi de l'atelier, l'archi des buts également."]
