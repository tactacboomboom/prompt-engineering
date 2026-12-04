#!/bin/bash
# usage : lancer.sh <dossier> <modèle> <outils>
cd "$1" || exit 1
claude -p --model "$2" --disable-slash-commands --allowedTools "$3" --output-format json \
  "Lis le fichier bac-0/brief.md et applique-le à la lettre." > run.json 2> run.err
python -c "import json,sys;d=json.load(open('run.json',encoding='utf-8'));print(sys.argv[1],'cost',round(d.get('total_cost_usd',0),3),'s',round(d.get('duration_ms',0)/1000),'err',d.get('is_error'))" "$1"
