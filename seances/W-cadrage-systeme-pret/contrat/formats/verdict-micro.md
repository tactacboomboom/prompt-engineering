# Format verdict-micro

Une ligne par élément du micro but, puis une ligne par critère de la PORTE, puis les manques, puis une ligne de verdict. Rien d'autre :
`E<n> | "<premiers mots de l'élément>" | GARDER | "<citation mot pour mot>" | <raison>` (ou CORRIGER : la correction ; ou RETIRER)
`P<k> | OUI | <raison>` (ou NON), pour k de 1 à 5
`MANQUE | "<citation mot pour mot>" | <ce que le micro but ne couvre pas>`
`VERDICT | ACCEPTE` ou `VERDICT | A REPRENDRE`
Aucun caractère `|` à l'intérieur des champs.

```format
{"type": "lignes", "motif": "(E[0-9]+ [|] \"[^|]+\" [|] (GARDER|CORRIGER|RETIRER) [|] \"[^|]*\" [|] [^|]+|P[1-5] [|] (OUI|NON) [|] [^|]+|MANQUE [|] \"[^|]+\" [|] [^|]+|VERDICT [|] (ACCEPTE|A REPRENDRE))", "min": 7}
```
