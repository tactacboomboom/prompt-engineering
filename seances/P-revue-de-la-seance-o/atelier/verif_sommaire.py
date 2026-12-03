"""Contrôle mécanique d'une note de sommaire. Usage : python verif_sommaire.py raw.md sommaire.md"""
import re
import sys
from collections import Counter

raw = open(sys.argv[1], encoding="utf-8").read().split("\n")
note = open(sys.argv[2], encoding="utf-8").read().split("\n")
nraw = len(raw)
nonvides = {i + 1 for i, l in enumerate(raw) if l.strip()}
defauts = []

BLOC = re.compile(r"^\*\*(\d+)\. (.+?)\*\*( \(↩ (\d+)\))?((?: · (?:toi|IA) L\d+(?:-\d+)?)+)$")
PLAGE = re.compile(r"(toi|IA) L(\d+)(?:-(\d+))?")

# G27, G28 : en-tête
if note[0] != "# Sommaire":
    defauts.append("G27/G28 : première ligne n'est pas « # Sommaire »")
m = re.match(r"^(\d+) blocs$", note[1]) if len(note) > 1 else None
annonce = int(m.group(1)) if m else None
if annonce is None:
    defauts.append("G27 : 2e ligne n'est pas « <n> blocs »")

blocs, transitions, ordre = [], [], []
for i, l in enumerate(note[2:], start=3):
    if not l.strip():
        continue
    b = BLOC.match(l)
    if b:
        blocs.append((i, b))
        ordre.append("B")
    elif l.startswith("  ↓ "):
        transitions.append((i, l[4:]))
        ordre.append("T")
    else:
        defauts.append(f"G19/G27 : ligne {i} hors format : {l[:60]}")
    if "->" in l:
        defauts.append(f"G20 : flèche -> ligne {i}")

# G19 : lignes vides autour
for i, l in enumerate(note[2:], start=3):
    if l.strip() and note[i - 2].strip() and i > 3:
        defauts.append(f"G19 : ligne {i} sans ligne vide avant")

# G1
if annonce is not None and annonce != len(blocs):
    defauts.append(f"G1 : annonce {annonce}, listés {len(blocs)}")
# G10 : alternance B T B ... B
attendu = ["B", "T"] * (len(blocs) - 1) + ["B"]
if ordre != attendu:
    defauts.append(f"G10 : séquence {''.join(ordre)}")
# G15
nums = [int(b.group(1)) for _, b in blocs]
if nums != list(range(nums[0], nums[0] + len(nums))) or nums[0] not in (0, 1):
    defauts.append(f"G15 : numéros {nums}")

couvert = set()
dernier = len(blocs) - 1
for k, (i, b) in enumerate(blocs):
    titre = b.group(2)
    mots = len(titre.replace(":", " ").replace("-", " ").split())
    if mots > 6:
        defauts.append(f"G5 : bloc {b.group(1)}, titre de {mots} mots")
    plages = PLAGE.findall(b.group(5))
    qui = [p[0] for p in plages]
    if int(b.group(1)) == 0:
        ok = qui == ["IA"]
    elif k == dernier:
        ok = qui in (["toi", "IA"], ["toi"])
    else:
        ok = qui == ["toi", "IA"]
    if not ok:
        defauts.append(f"G14 : bloc {b.group(1)}, plages {qui}")
    for _, a, z in plages:
        a, z = int(a), int(z or a)
        if a > z or z > nraw:
            defauts.append(f"G29 : bloc {b.group(1)}, plage L{a}-{z} (raw = {nraw} lignes)")
        couvert |= set(range(a, z + 1))
    if b.group(4) and int(b.group(4)) >= int(b.group(1)):
        defauts.append(f"G18 : bloc {b.group(1)}, renvoi vers un bloc non antérieur")

perdues = sorted(nonvides - couvert)
if perdues:
    defauts.append(f"G30 : lignes non vides non couvertes : {perdues}")

# G11, G12
def deb(t):
    return " ".join(t.lower().split()[:2])

def fin(t):
    return " ".join(t.lower().rstrip(".").split()[-2:])

n = len(transitions)
for nom, f in (("début", deb), ("fin", fin)):
    c = Counter(f(t) for _, t in transitions).most_common(1)
    if n >= 3 and c and c[0][1] >= n / 3:
        defauts.append(f"G11 : {c[0][1]}/{n} transitions avec la même formule de {nom} : « {c[0][0]} »")
for i, t in transitions:
    phrases = len(re.findall(r"[.!?…](?:\s|$)", t))
    if phrases > 2:
        defauts.append(f"G12 ? ligne {i} : {phrases} fins de phrase (à lire)")

print(f"raw : {nraw} lignes, {len(nonvides)} non vides ; note : {len(blocs)} blocs, {n} transitions")
print("\n".join(defauts) if defauts else "Aucun défaut mécanique.")
