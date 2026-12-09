"""Séance AK : tour 1 du SaaS v1, partie B (étapes 9 et 10), projet simulé dans AJ/projet.
Usage : python -I -X utf8 ak.py <racine_prompt_engineering> etape9|contradictions|etape10
"""
import hashlib
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path

R = Path(sys.argv[1]).resolve()
P = R / "seances/AJ-tour-1-etapes-1-a-8/projet"
AT = Path.home() / "ateliers/AK-tour1"
DATE = "2026-12-09"
PLAFOND_AGENTS_USD = 1.0
CHAMPS_AXIOME = ["id", "règle", "qui", "classe", "verrou", "origine"]
NB_REGLES_ATTENDU = 12  # chiffre annoncé à l'utilisateur
PROTO = ["protocole/axiomes.md", "protocole/contrat-type.md", "protocole/grille-type.md", "docs/protocole.md"]
VIDES = set("jamais seul seuls seule tout toute toutes tous fichier fichiers après avant leur leurs sans dans pour comme "
            "avec ou une un des les la le du de et est sont qui que se sur par ne pas tant".split())


def sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def stop(msg):
    print("ARRÊT :", msg)
    sys.exit(1)


def lire(rel):
    return (P / rel).read_text(encoding="utf-8")


def entete(t):
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return dict(l.split(":", 1) for l in m.group(1).splitlines()) if m else None


def axiomes():
    lignes = [l for l in lire("protocole/axiomes.md").splitlines() if l.startswith("| R-")]
    regles = []
    for l in lignes:
        cases = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cases) != len(CHAMPS_AXIOME):
            stop(f"ligne mal formée : {l[:60]}")
        regles.append(dict(zip(CHAMPS_AXIOME, cases)))
    return regles


def remplir_empreintes():
    """Remplace parent_hash: AUTO par l'empreinte du fichier parent (contenu entier)."""
    ids = {}
    for f in ["horizon/contrat-horizon.md"] + PROTO:
        e = entete(lire(f))
        ids[e["id"].strip()] = f
    for f in PROTO:
        t = lire(f)
        if "parent_hash: AUTO" in t:
            parent = entete(t)["parent"].strip()
            t = t.replace("parent_hash: AUTO", "parent_hash: " + sha(lire(ids[parent])), 1)
            (P / f).write_text(t, encoding="utf-8")


def etape9():
    remplir_empreintes()
    regles = axiomes()
    plafond = int(entete(lire("protocole/axiomes.md"))["plafond_regles"])
    if len(regles) != NB_REGLES_ATTENDU:
        stop(f"{len(regles)} règles lues, {NB_REGLES_ATTENDU} annoncées")
    mal_classees = [r["id"] for r in regles if r["classe"] not in ("verrou", "jugement")]
    jamais_sans_verrou = [r["id"] for r in regles if "Jamais" in r["règle"] and
                          (r["classe"] != "verrou" or not r["verrou"].startswith("V-"))]
    verrou_sans_jamais = [r["id"] for r in regles if r["classe"] == "verrou" and "Jamais" not in r["règle"]]
    sans_origine = [r["id"] for r in regles if not r["origine"] or r["origine"] == "—"]
    mots = {r["id"]: {m for m in re.findall(r"\w{5,}", r["règle"].lower()) if m not in VIDES} for r in regles}
    suspectes = [(a["id"], b["id"], sorted(mots[a["id"]] & mots[b["id"]]))
                 for a, b in itertools.combinations(regles, 2) if mots[a["id"]] & mots[b["id"]]]
    print(f"Étape 9 · règles {len(regles)} / plafond {plafond} · mal classées {mal_classees} · "
          f"« jamais » sans verrou {jamais_sans_verrou} · verrou sans « jamais » {verrou_sans_jamais} · "
          f"sans origine {sans_origine}")
    print(f"        paires suspectes (mots communs) : {len(suspectes)}")
    for a, b, m in suspectes:
        print(f"          {a} × {b} : {', '.join(m)}")
    emp = {f: sha(lire(f)) for f in PROTO}
    (P / "lineage/protocole-version.json").write_text(json.dumps({"id": "P-001@v1", "date": DATE, "empreintes": emp},
                                                         ensure_ascii=False, indent=1), encoding="utf-8")
    ok = len(regles) <= plafond and not (mal_classees or jamais_sans_verrou or verrou_sans_jamais or sans_origine)
    print("        contrôle script :", "ok" if ok else "ÉCHEC", "· reste : contradictions (séance neuve) et ton accord")


CONSIGNE_CONTRA = """Voici les règles d'un projet (transformer un livre PDF en livre audio), écrites pour encadrer le travail d'agents IA. Chaque règle a une classe : « verrou » (un script refuse) ou « jugement » (une personne ou une IA décide).

{regles}

Ta tâche : trouver les paires de règles qui se contredisent, c'est-à-dire qu'on ne peut pas respecter toutes les deux dans au moins un cas concret.
Pour chaque paire : les deux identifiants, le cas concret où elles se heurtent (une phrase), et "certain" ou "possible".
Ne propose aucune correction, n'ajoute aucune règle, ne juge pas la qualité des règles. Si tu ne trouves aucune contradiction, rends une liste vide.

Réponds UNIQUEMENT par un JSON valide, sans texte autour :
{{"contradictions": [{{"a": "R-xx", "b": "R-yy", "cas": "...", "force": "certain"}}]}}"""


def lancer(nom, modele, texte):
    d = AT / "agents" / nom
    d.mkdir(parents=True, exist_ok=True)
    if (d / "sortie.json").exists():
        return json.loads((d / "sortie.json").read_text(encoding="utf-8"))
    (d / "entree.txt").write_text(texte, encoding="utf-8")
    p = subprocess.run(["claude", "-p", "Suis la consigne reçue sur l'entrée standard.", "--model", modele, "--tools", "",
                        "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                        "--output-format", "json"],
                       input=texte, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=1800)
    if p.returncode != 0:
        stop(f"{nom} : code {p.returncode} {p.stderr[:300]}")
    meta = json.loads(p.stdout)
    data = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", meta["result"].strip()))
    (d / "sortie.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(P / "registres/appels-agent.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"agent": nom, "modele": modele, "cout_usd": meta.get("total_cost_usd"), "date": DATE},
                           ensure_ascii=False) + "\n")
    print(f"  {nom} ({modele}) : {meta.get('total_cost_usd')} $")
    return data


def contradictions():
    regles = axiomes()
    texte = CONSIGNE_CONTRA.format(regles="\n".join(f"{r['id']} ({r['classe']}) : {r['règle']}" for r in regles))
    ids = {r["id"] for r in regles}
    res = {n: lancer(n, m, texte) for n, m in (("contra-opus", "opus"), ("contra-sonnet", "sonnet"))}
    out = ["# Contradictions cherchées par 2 séances neuves (étape 9, 2026-12-09)", ""]
    paires = {}
    for n, d in res.items():
        out.append(f"## {n} : {len(d['contradictions'])} paire(s)")
        for c in d["contradictions"]:
            if c["a"] not in ids or c["b"] not in ids:
                stop(f"{n} cite une règle inconnue : {c}")
            k = tuple(sorted((c["a"], c["b"])))
            paires.setdefault(k, []).append(n)
            out.append(f"- {k[0]} × {k[1]} ({c['force']}) : {c['cas']}")
        out.append("")
    out.append("## Comparaison")
    for k, qui in sorted(paires.items()):
        out.append(f"- {k[0]} × {k[1]} : {' et '.join(qui)}")
    (P / "protocole/contradictions.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Étape 9 · paires trouvées : {len(paires)} (communes {sum(len(v) == 2 for v in paires.values())})")


if __name__ == "__main__":
    {"etape9": etape9, "contradictions": contradictions}[sys.argv[2]]()
