# Format tranche-buts

Une ligne par question, rien d'autre (pas de titre), l'une de ces deux formes :
`Q<n> | RETENU a | "<citation mot pour mot>" | demande` (ou `RETENU b`, ou source `horizon`)
`Q<n> | FINALE | a) <sens 1> | b) <sens 2>`
Aucun caractère `|` à l'intérieur des champs.

```format
{"type": "lignes", "motif": "Q[0-9]+ [|] (RETENU [ab] [|] \"[^|]+\" [|] (demande|horizon)|FINALE [|] a[)] [^|]+ [|] b[)] [^|]+)", "min": 1}
```
