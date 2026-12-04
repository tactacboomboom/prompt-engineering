# Consigne : appariement erreurs → heuristiques

## À quoi sert ce travail
Ton appariement servira à ceci : « Pour chaque erreur réelle relevée dans les séances P, R et S, trouver quelle heuristique du rapport l'aurait évitée, ou « aucune ». On en tire le nombre d'heuristiques qui ont servi au moins une fois. »
Ta part : pour chaque erreur, dire quelle(s) heuristique(s) l'aurai(en)t évitée, ou AUCUNE. Tu ne comptes rien, tu ne fais aucun total : des scripts s'en chargent à partir de ton fichier.

## Entrées
- `erreurs.md` : la liste des erreurs. Chaque erreur est un bloc qui commence par `## E` suivi de trois chiffres (son identifiant), puis les lignes `seance: `, `fichier: `, `auteur: `, `citation: `, `situation: `, `description: `, `preuve: `, `variante_de: `. `auteur:` vaut `IA`, `sous-agent` ou `utilisateur`.
- `ph.jsonl` : une ligne JSON par heuristique, avec les champs `numero`, `titre`, `texte`.
- Le dossier `sources/` : tu n'y lis que le fichier indiqué par la ligne `fichier:` de chaque erreur, et seulement la partie définie en D0.
Tu n'utilises rien d'autre. Les erreurs de `erreurs.md` sont tenues pour acquises : tu ne les remets pas en cause.

## Tâche
Pour **chaque** erreur de `erreurs.md`, compare-la à **chaque** heuristique de `ph.jsonl`. Retiens toutes les heuristiques qui l'auraient évitée (définition D1), avec leur genre d'action et leur niveau de certitude. Si aucune ne l'aurait évitée, la réponse est AUCUNE (définition D2). Écris le résultat dans `appariement.md` au format fixe décrit plus bas.

## Définitions (à appliquer telles quelles)

**D0 — Ce que tu sais de l'erreur.** Uniquement :
- ce qu'écrivent ses lignes `auteur:`, `citation:`, `situation:` et `description:` ;
- le contenu du fichier indiqué par `fichier:`, depuis son début jusqu'à la ligne de l'acte incluse. La ligne de l'acte est la ligne du fichier qui contient le texte de `citation:` ; si plusieurs lignes le contiennent, c'est celle qui correspond à `situation:`. Tu ne lis rien après cette ligne : l'auteur ne le savait pas encore.
« L'auteur » désigne, dans toute la suite, le participant nommé par `auteur:`.

**D1 — « L'heuristique aurait évité l'erreur ».** Vrai seulement si les trois conditions sont remplies :
1. **Déclenchement.** La situation de l'erreur (D0) remplit les conditions que pose le texte de l'heuristique (champ `titre` ou `texte`) : ses « quand », « si », « avant de », « pour tout… ». Si l'heuristique ne pose aucune condition, elle se déclenche quand l'acte cité est du genre d'acte qu'elle vise (une commande pour une règle sur les commandes, une affirmation pour une règle sur les affirmations, etc.). Le genre visé est celui que nomment les mots de l'heuristique, pris au sens propre, avec toutes les qualités qu'elle lui donne : une règle sur les « commandes destructrices » vise seulement les commandes qui suppriment ou écrasent quelque chose, pas toute commande.
2. **Action.** Appliqué à cette situation, le texte de l'heuristique dit ce que l'auteur aurait fait ou se serait interdit à ce moment. Tu notes le genre de cette action dans le champ `action` :
   - `precise` : tu peux dire en une phrase une chose concrète qui nomme quoi faire et sur quoi (quelle vérification, quelle commande, quel fichier, quelle affirmation ne pas faire). Une consigne générale (« vérifier avant d'affirmer ») est `precise` si, appliquée à cette situation, elle donne une telle chose concrète ;
   - `generale` : le texte ne donne qu'une attitude sans chose concrète (« être prudent », « bien réfléchir »).
3. **Empêchement.** Si l'auteur avait appliqué l'heuristique, il n'aurait pas commis l'acte cité. Tu notes le niveau dans le champ `certitude` :
   - `certaine` : l'heuristique interdit directement cet acte ; ou l'action lui aurait forcément fait connaître le fait qui rend l'acte faux, tel que l'écrit `description:` ;
   - `probable` : d'après les faits écrits (D0 et heuristique), appliquer l'heuristique l'aurait plus probablement qu'improbablement empêché de commettre l'acte, sans que ce soit forcé ;
   - `possible` : appliquer l'heuristique porte sur l'élément faux de l'acte et aurait pu l'empêcher, mais rien d'écrit ne le rend plus probable qu'improbable.

Faux dans ces cas : l'heuristique parle seulement du même thème sans porter sur l'élément faux de l'acte ; elle aurait seulement aidé à repérer ou réparer l'erreur après coup ; il faut supposer un fait pour faire le lien. **Un fait est supposé** s'il n'est écrit ni dans ce que D0 te donne, ni dans `titre` ou `texte` de l'heuristique, et ne s'en déduit pas (exemple : supposer que tel fichier existait, que l'auteur savait telle chose, qu'une commande aurait donné un résultat que rien d'écrit n'annonce). Une déduction qui n'utilise que des faits écrits n'est pas une supposition. En particulier, conclure qu'une vérification aurait montré un fait écrit dans `description:` est une déduction (exemple : `description:` dit que le fichier n'existait pas ; lister le dossier l'aurait montré).

**D2 — AUCUNE.** Aucune heuristique de `ph.jsonl` ne remplit D1 pour cette erreur, à aucun niveau de certitude.

**D3 — Extrait mot pour mot.** La phrase entière du champ `titre` ou `texte` de l'heuristique qui contient l'action de D1 (condition 2), copiée caractère pour caractère depuis la **valeur décodée** du champ (un `\n` du fichier `ph.jsonl` est un saut de ligne, un `é` est un `é`), sans coupure interne, sans « … », sans reformulation.
- Une *fin de phrase* est : un `.`, `!` ou `?` suivi d'une espace puis d'une lettre majuscule ; ou un `.`, `!` ou `?` suivi d'un saut de ligne ou placé à la fin du champ ; ou un saut de ligne. Un point suivi d'autre chose (comme dans `revue-O.md`, `3.5` ou `p. ex. le`) ne termine pas la phrase.
- Une phrase va du début du champ, ou du premier caractère qui n'est ni une espace ni un saut de ligne après une fin de phrase, jusqu'à la fin de phrase suivante incluse si c'est un `.`, `!` ou `?`, ou jusqu'au caractère qui précède le saut de ligne, ou jusqu'à la fin du champ.
- L'extrait ne contient donc jamais de saut de ligne. Si l'action tient sur plusieurs phrases, prends la première qui la contient.
Un script décodera ta ligne JSON et vérifiera que la valeur de l'extrait figure telle quelle dans la valeur décodée de `titre` ou `texte` de l'heuristique indiquée.

**D4 — Heuristique.** Une ligne de `ph.jsonl`, désignée par la valeur de son champ `numero`, recopiée exactement.

## Format de sortie : `appariement.md`
Une ligne par erreur de `erreurs.md`, dans l'ordre des identifiants. Chaque ligne est un objet JSON valide, seul sur sa ligne. Rien d'autre dans le fichier (pas de titre, pas de ligne vide, pas de commentaire).

Erreur évitée par au moins une heuristique :
```
{"erreur": "E001", "heuristiques": [{"numero": <valeur de numero>, "extrait": "passage mot pour mot", "action": "precise", "certitude": "certaine"}, {"numero": <valeur de numero>, "extrait": "passage mot pour mot", "action": "generale", "certitude": "possible"}]}
```
Erreur évitée par aucune heuristique :
```
{"erreur": "E002", "heuristiques": "AUCUNE"}
```

Règles du format :
- `erreur` : l'identifiant exact de `erreurs.md` (ex. `E001`). Chaque identifiant apparaît exactement une fois.
- `heuristiques` vaut soit une liste d'au moins un objet, soit la chaîne `"AUCUNE"`. La liste vide `[]` est interdite : écris `"AUCUNE"` à la place.
- Chaque objet de la liste a exactement quatre clés, dans cet ordre : `numero`, `extrait`, `action`, `certitude`.
- `numero` : même valeur et même type JSON que dans `ph.jsonl`.
- Une heuristique apparaît au plus une fois par ligne, avec un seul extrait.
- `extrait` : chaîne JSON dont la valeur est l'extrait de D3 ; échappe `"` en `\"` et `\` en `\\` comme le veut JSON, sans autre modification.
- `action` vaut exactement `"precise"` ou `"generale"` (sans accent).
- `certitude` vaut exactement `"certaine"`, `"probable"` ou `"possible"`.
- `"AUCUNE"` est écrit exactement ainsi, en majuscules, comme chaîne (pas dans une liste).

## Traçabilité
Chaque définition est justifiée par une phrase de `but.md` :

- **D0 — Ce que tu sais de l'erreur** : « Pour chaque erreur réelle relevée dans les séances P, R et S, trouver quelle heuristique du rapport l'aurait évitée » — juger qu'une heuristique « l'aurait évitée » demande la situation réelle de l'auteur au moment de l'acte ; une phrase `situation:` ne suffit pas toujours, d'où la lecture du fichier de la séance jusqu'à l'acte ; rien après l'acte, car l'auteur ne le savait pas. L'auteur est celui que nomme `auteur:`, puisque `but.md` ne limite pas « chaque erreur réelle » à un auteur.
- **D1 — « aurait évité »** : même phrase — « évitée » : l'erreur n'aurait pas eu lieu, d'où l'exclusion du simple thème commun et de la réparation après coup ; « des prompts non ambigus » — le déclenchement, le genre d'acte visé, l'action et la supposition sont définis par des tests à appliquer, pas laissés à l'appréciation. *Champs `action` et `certitude`* : `but.md` ne dit ni si une heuristique sans action concrète compte, ni si « l'aurait évitée » demande la certitude ; ces deux seuils ne sont pas choisis ici, chaque niveau est noté pour qu'un script le compte à part (« des scripts qui calculent »). *Déduction du fait de `description:`* : l'erreur est « réelle », son fait est écrit ; en déduire ce qu'une vérification aurait montré n'ajoute aucun fait. « Toutes les heuristiques » : « On en tire le nombre d'heuristiques qui ont servi au moins une fois » — une heuristique qui aurait évité une erreur a servi, qu'une autre l'eût aussi évitée ou non.
- **D2 — AUCUNE** : « trouver quelle heuristique du rapport l'aurait évitée, ou « aucune ». »
- **D3 — Extrait mot pour mot** : « Consigne de l'utilisateur : « rien in line », une équipe, des prompts non ambigus, des scripts qui calculent. » — l'extrait exact permet à un script de vérifier que le passage invoqué existe dans l'heuristique ; la valeur décodée est celle que le script compare après lecture du JSON ; la règle de fin de phrase ôte le choix de la longueur, y compris devant les points de `revue-O.md`, `3.5` ou `p. ex.`.
- **D4 — Heuristique** : « On en tire le nombre d'heuristiques qui ont servi au moins une fois. » — chaque heuristique doit être identifiée sans ambiguïté pour être comptée par script.
- **Format fixe (une ligne JSON par erreur)** : « des scripts qui calculent » et « On en tire le nombre d'heuristiques qui ont servi au moins une fois. » — le comptage se fait par script à partir de ce fichier ; une seule forme pour « aucune » (`"AUCUNE"`, jamais `[]`) ; des valeurs fermées pour `action` et `certitude`.
