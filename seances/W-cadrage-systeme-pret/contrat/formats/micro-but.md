# Format micro-but

Markdown. Chaque ligne non vide est soit un titre (`#`, `##` ou `###`), soit un élément
qui porte sa justification entre crochets : `[Q<n>]`, `[FINALE Q<n>]` ou `["<citation mot pour mot>"]`.
Une ligne sans justification est refusée. Au moins 4 lignes.

```format
{"type": "lignes", "motif": "(#{1,3} .+|.*[[](FINALE )?Q[0-9]+[]].*|.*[[]\"[^]]+\"[]].*)", "min": 4}
```
