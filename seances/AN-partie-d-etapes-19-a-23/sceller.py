# Séance AN : remplit parent_hash (empreinte du fichier parent) dans les .md de scrum/ et backlog/.
# Usage : python -X utf8 sceller.py <racine projet>. Parent = premier id de « parent: » ; ordre : parents d'abord.
import re, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "scripts/verrous"))
from commun import entete, sha
def ids():
    out = {}
    for d in ("horizon", "docs", "protocole", "scrum", "backlog"):
        for f in (R / d).rglob("*.md"):
            e = entete(f.read_text(encoding="utf-8"))
            if e and e.get("id"): out[e["id"]] = f
    return out
cibles = sorted([*(R / "scrum").rglob("*.md"), *(R / "backlog").rglob("*.md")], key=lambda f: len(f.parts))
for _ in range(4):  # profondeur : PG → E → T
    m = ids()
    for f in cibles:
        b = f.read_bytes(); t = b.decode("utf-8")
        e = entete(t.replace("\r\n", "\n")) or {}
        p = e.get("parent", "").split(",")[0].strip()
        if not p: continue
        h = sha(m[p].read_bytes())
        n = re.sub(r"^parent_hash: .*$", f"parent_hash: {h}", t, count=1, flags=re.M)
        if n != t: f.write_bytes(n.encode("utf-8"))
print("scellés :", [f.relative_to(R).as_posix() for f in cibles])
