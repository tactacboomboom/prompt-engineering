set -u; A="$HOME/ateliers/T2"; C="$A/commun"; L="$HOME/ateliers/T/lancer.sh"
prep() { D="$A/$1"; rm -rf "$D"; mkdir -p "$D/bac-0"; shift; for f in "$@"; do cp "$f" "$D/bac-0/"; done; }
sortie() { for f in "$A/$1/$2" "$A/$1/bac-0/$2"; do [ -s "$f" ] && { cp "$f" "$A/$1/$2" 2>/dev/null; return 0; }; done; echo "ARRÊT : $1/$2 manque"; exit 1; }
ENTETE="Tu es un agent isolé. Tu travailles dans le dossier courant. Tes entrées sont dans bac-0/ et nulle part ailleurs. Écris ta sortie à la racine du dossier courant, au nom exact donné. Seule source d'exigences : bac-0/demande.md et bac-0/horizon.md (mots de l'utilisateur). Méthode : bac-0/protocole-ia.md."
# 1. éclater, A et B à l'aveugle
for x in A B; do prep 1-eclater-$x "$C/demande.md" "$C/horizon.md" "$C/protocole-ia.md"
printf '%s\n\nApplique l étape 1 du protocole (éclater) à bac-0/demande.md, en particulier à « ce que mes précédesseurs ont compris », « architecture fonctionnelle », « sans fuite », « SOLID ». Ne réponds à aucune question. Sortie : questions.md, un bloc par question :\n## Q<n>\nexpression : "<mots exacts de demande.md>"\nsens :\n- a) ...\n- b) ...\n' "$ENTETE" > "$A/1-eclater-$x/bac-0/brief.md"; done
"$L" "$A/1-eclater-A" opus "Read,Write,Glob" & "$L" "$A/1-eclater-B" opus "Read,Write,Glob" & wait
sortie 1-eclater-A questions.md; sortie 1-eclater-B questions.md
# 2. trancher contre l'horizon
prep 2-trancher "$C/demande.md" "$C/horizon.md" "$C/erreur.md" "$C/protocole-ia.md"; cp "$A/1-eclater-A/questions.md" "$A/2-trancher/bac-0/questions-A.md"; cp "$A/1-eclater-B/questions.md" "$A/2-trancher/bac-0/questions-B.md"
printf '%s\n\nFusionne les questions de bac-0/questions-A.md et questions-B.md qui portent sur la même ambiguïté. Tranche chacune en choisissant le sens que bac-0/horizon.md, bac-0/demande.md ou bac-0/erreur.md appuient, avec une citation mot pour mot de ces fichiers. Si aucun ne tranche, écris FINALE et les 2 sens restants. Sortie 1 : tranche.md, un bloc par question : ## Q<n> / expression / sens retenu / citation : "..." (fichier). Sortie 2 : demande-precisee.md : la demande réécrite avec les sens retenus, chaque précision suivie de [Q<n>].\n' "$ENTETE" > "$A/2-trancher/bac-0/brief.md"
"$L" "$A/2-trancher" opus "Read,Write,Glob"; sortie 2-trancher tranche.md; sortie 2-trancher demande-precisee.md
# 3. principes : garder ou rejeter, A et B à l'aveugle
for x in A B; do prep 3-tri-$x "$C/horizon.md" "$C/erreur.md" "$C/predecesseurs.md" "$C/protocole-ia.md" "$A/2-trancher/demande-precisee.md"; cp "$C/demande.md" "$A/3-tri-$x/bac-0/"
printf '%s\n\nPour chaque principe de bac-0/predecesseurs.md (un par nom propre ou cas), dis s il sert bac-0/demande-precisee.md ET s il aurait évité l erreur de bac-0/erreur.md. GARDE seulement si les deux citations existent. Sortie : principes.md, une ligne par principe, rien d autre :\n<Nom> | GARDE ou REJET | "<citation de predecesseurs.md>" | "<citation de demande-precisee.md ou horizon.md, ou vide>" | "<citation de erreur.md, ou vide>" | <ce que le principe exige concrètement de l architecture, une phrase>\n' "$ENTETE" > "$A/3-tri-$x/bac-0/brief.md"; done
"$L" "$A/3-tri-A" opus "Read,Write,Glob" & "$L" "$A/3-tri-B" opus "Read,Write,Glob" & wait
sortie 3-tri-A principes.md; sortie 3-tri-B principes.md
python - "$A/3-tri-A/principes.md" "$A/3-tri-B/principes.md" "$A/principes-gardes.md" <<'PY'
import sys
def lire(p):
    d={}
    for l in open(p,encoding='utf-8'):
        c=[x.strip() for x in l.split('|')]
        if len(c)>=6: d[c[0]]=(c[1].upper(),l.strip())
    return d
a,b=lire(sys.argv[1]),lire(sys.argv[2])
out=open(sys.argv[3],'w',encoding='utf-8'); acc=0
for k in sorted(set(a)|set(b)):
    va,vb=a.get(k,('ABSENT',''))[0],b.get(k,('ABSENT',''))[0]
    acc+=va==vb
    if va=='GARDE' and vb=='GARDE': out.write(a[k][1]+'\n')
    if va!=vb: out.write(f'DÉSACCORD {k} : A={va} B={vb}\n')
print('principes',len(set(a)|set(b)),'accord',acc)
PY
# 4. juge du brouillon
prep 4-juge "$C/brouillon.md" "$C/demande.md" "$C/horizon.md" "$C/erreur.md" "$A/2-trancher/demande-precisee.md" "$A/principes-gardes.md"
printf '%s\n\nJuge bac-0/brouillon.md (hypothèse de l orchestrateur) avec bac-0/principes-gardes.md (lignes GARDE ; une ligne DÉSACCORD = principe non retenu) et bac-0/demande-precisee.md. Sortie : critique.md : pour chaque élément du brouillon, GARDER, CORRIGER (comment) ou RETIRER, avec le principe gardé ou la citation de la demande qui le justifie ; puis les exigences des principes gardés que le brouillon ne couvre pas. Un élément que rien ne justifie est RETIRER.\n' "$ENTETE" > "$A/4-juge/bac-0/brief.md"
"$L" "$A/4-juge" opus "Read,Write,Glob"; sortie 4-juge critique.md
# 5. producteur
prep 5-architecture "$C/brouillon.md" "$C/demande.md" "$C/horizon.md" "$A/2-trancher/demande-precisee.md" "$A/principes-gardes.md" "$A/4-juge/critique.md"
printf '%s\n\nÉcris architecture.md : l architecture qui répond à bac-0/demande-precisee.md, en appliquant bac-0/critique.md au brouillon. Chaque élément porte entre crochets le principe gardé ou la [Q<n>] qui le justifie. Aucun élément sans justification. Termine par une section « Pannes évitées » : pour chaque faute de bac-0/erreur.md, l élément qui la rend impossible. Pas de code.\n' "$ENTETE" > "$A/5-architecture/bac-0/brief.md"
"$L" "$A/5-architecture" opus "Read,Write,Glob"; sortie 5-architecture architecture.md
echo FIN
