set -u; A="$HOME/ateliers/T"; R="$A/3-releve"; G="$A/2b-alignement"
trouve() { for f in "$1/$2" "$1/bac-0/$2"; do [ -s "$f" ] && { echo "$f"; return 0; }; done; echo "MANQUE $1/$2" >&2; return 1; }
"$A/lancer.sh" "$R" sonnet "Read,Write,Glob" || exit 1
E=$(trouve "$R" erreurs.md) || exit 1; cp "$E" "$R/erreurs.md" 2>/dev/null; echo "erreurs: $(grep -c '^## E' "$R/erreurs.md")"
python "$G/verif_citations.py" "$R/erreurs.md" "$R" > "$R/verif.txt"; echo "citations code $?"; tail -4 "$R/verif.txt"
for x in A B; do D="$A/4-app-$x"; rm -rf "$D"; mkdir -p "$D/bac-0"; cp "$A/1e-reprise2/brief-appariement.md" "$D/bac-0/brief.md"; cp "$R/erreurs.md" "$G/ph.jsonl" "$D/"; done
"$A/lancer.sh" "$A/4-app-A" opus "Read,Write,Glob" & "$A/lancer.sh" "$A/4-app-B" opus "Read,Write,Glob" & wait
FA=$(trouve "$A/4-app-A" appariement.md) || exit 1; FB=$(trouve "$A/4-app-B" appariement.md) || exit 1
python "$G/bilan.py" "$FA" "$FB" "$R/erreurs.md" "$G/ph.jsonl" > "$A/bilan.md"; echo "bilan code $?"
