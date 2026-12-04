# Format questions-buts

Une ligne par ambiguïté, rien d'autre (pas de titre) :
`Q<n> | "<mots exacts de la DEMANDE>" | a) <sens 1> | b) <sens 2>`
Au moins 3 lignes. Aucun caractère `|` à l'intérieur des champs.

```format
{"type": "lignes", "motif": "Q[0-9]+ [|] \"[^|]+\" [|] a[)] [^|]+ [|] b[)] [^|]+", "min": 3}
```
