"""Verrou étape 8 : accord entre deux juges sur les verdicts oui/non.
Usage : python verif_accord.py grille.md verdicts-juge1.md verdicts-juge2.md
Chaque fichier de verdicts : blocs « ## Q<n> » avec une ligne « Verdict : oui|non »."""
import re
import sys


def verdicts(chemin):
    v = {}
    for b in re.split(r"^(?=## Q)", open(chemin, encoding="utf-8").read(), flags=re.M)[1:]:
        q = re.match(r"## Q(\d+)", b).group(1)
        m = re.search(r"^Verdict : (oui|non)\b", b, re.M | re.I)
        v[q] = m.group(1).lower() if m else "?"
    return v


qs = re.findall(r"^## Q(\d+)\b", open(sys.argv[1], encoding="utf-8").read(), re.M)
a, b = verdicts(sys.argv[2]), verdicts(sys.argv[3])
manque = [q for q in qs if a.get(q, "?") == "?" or b.get(q, "?") == "?"]
communs = [q for q in qs if q not in manque]
accords = [q for q in communs if a[q] == b[q]]
n = len(communs)
po = len(accords) / n if n else 0
pa = sum(1 for q in communs if a[q] == "oui") / n if n else 0
pb = sum(1 for q in communs if b[q] == "oui") / n if n else 0
pe = pa * pb + (1 - pa) * (1 - pb)
kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
print(f"questions : {len(qs)} · jugées par les deux : {n} · accord : {len(accords)}/{n} ({po:.0%}) · kappa : {kappa:.2f}")
print("oui juge 1 : %d · oui juge 2 : %d" % (sum(a[q] == "oui" for q in communs), sum(b[q] == "oui" for q in communs)))
if manque:
    print("SANS VERDICT : Q" + ", Q".join(manque))
dis = [q for q in communs if a[q] != b[q]]
print("DÉSACCORDS : " + (", ".join(f"Q{q} ({a[q]}/{b[q]})" for q in dis) if dis else "aucun"))
print("NON COMMUNS : " + (", ".join(f"Q{q}" for q in accords if a[q] == "non") or "aucun"))
