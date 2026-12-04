# Architecture des buts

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
- Variante a : chaque version est un fichier daté distinct et figé, `AAAA-MM-JJ.md`, dans le dossier de son niveau [FINALE Q2]
- Variante b : un seul fichier par niveau, dont les modifications successives sont suivies avec un historique des différences [FINALE Q2]
- Variante a : le versionnage repose seulement sur l'arborescence des dossiers et la convention de nommage des fichiers [FINALE Q11]
- Variante b : le versionnage est géré par un mécanisme outillé (dépôt git ou script) [FINALE Q11]
- Variante a : l'architecture fixe la règle : une nouvelle version d'horizon naît quand l'utilisateur redonne son but en ses mots, une nouvelle version de micro but naît chaque jour de travail [FINALE Q14]
- Variante b : l'architecture fixe seulement la structure physique où les versions sont rangées, sans règle de déclenchement [FINALE Q14]

## Mise en évidence et accès
- Variante a : le but courant se voit d'un coup d'œil par son nom, la date la plus récente de chaque dossier fait foi [FINALE Q3]
- Variante b : ce qui a changé entre deux versions du but est rendu visible [FINALE Q3]
- Variante a : le fichier qui fait foi se localise sans chercher, dernier fichier daté de `horizon/` ou de `micro/` [FINALE Q4]
- Variante b : une ancienne version se retrouve par sa date, et un passage précis par recherche dans les fichiers [FINALE Q4]

## Repères et sommaire
- Variante a : aucun sommaire ni emplacement de sommaire dans cette architecture [FINALE Q13]
- Variante b : un emplacement de sommaire est prévu, rempli plus tard ["Ensuite on verra pour le sommaire etc."] [FINALE Q13]
- Variante a : la navigation est ajoutée à l'intérieur du fichier du but, en tension avec le texte brut sans structure [FINALE Q9] [Q12]
- Variante b : un index séparé pointe vers les buts et leurs versions, le fichier du but reste brut [FINALE Q9] [Q12]
- Variante a : les mêmes repères de lecture servent à l'utilisateur et à l'agent [FINALE Q10]
- Variante b : des éléments propres à l'agent (métadonnées, balises) sont ajoutés hors du texte de l'utilisateur [FINALE Q10] [Q12]

## Place dans l'atelier
- Variante a : l'archi de l'atelier est l'organisation des dossiers et des étapes, les dossiers de buts y figurent à côté des étapes [FINALE Q15]
- Variante b : l'archi de l'atelier est le déroulé des séances entre l'utilisateur et l'agent, chaque séance partant du but qui fait foi [FINALE Q15]
