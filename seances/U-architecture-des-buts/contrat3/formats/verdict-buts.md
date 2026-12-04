# Format verdict-buts

Une ligne par élément de l'architecture, puis les manques, puis une ligne de verdict. Rien d'autre :
`E<n> | "<premiers mots de l'élément>" | GARDER | "<citation mot pour mot>" | <raison>` (ou CORRIGER : la correction ; ou RETIRER)
`MANQUE | "<citation mot pour mot>" | <ce que l'architecture ne couvre pas>`
`VERDICT | ACCEPTE` ou `VERDICT | A REPRENDRE`
Aucun caractère `|` à l'intérieur des champs.

```format
{"type": "lignes", "motif": "(E[0-9]+ [|] \"[^|]+\" [|] (GARDER|CORRIGER|RETIRER) [|] \"[^|]*\" [|] [^|]+|MANQUE [|] \"[^|]+\" [|] [^|]+|VERDICT [|] (ACCEPTE|A REPRENDRE))", "min": 2}
```
