"""verifier.py : vérificateur unique et générique (architecture 1.5).

Il lit la description d'un format dans formats/<nom>.md (bloc ```format, en JSON)
et juge si un fichier la respecte. Aucune copie du format n'est gardée ici (1.4).

Types de format reconnus :
  {"type": "json", "champs": {"<clé>": "texte|nombre|liste|objet|booleen", ...}}
  {"type": "lignes", "motif": "<regex que chaque ligne non vide respecte>", "min": <n>}

Usage : python verifier.py <fichier> <formats/nom.md>
"""
import json
import re
import sys

TYPES_JSON = {
    "texte": str,
    "nombre": (int, float),
    "liste": list,
    "objet": dict,
    "booleen": bool,
}


def lire_bloc(chemin_md, etiquette):
    """Renvoie le JSON du premier bloc ```<etiquette> d'un fichier .md."""
    with open(chemin_md, encoding="utf-8") as f:
        texte = f.read()
    m = re.search(r"```" + etiquette + r"\s*\n(.*?)\n```", texte, re.S)
    if not m:
        raise ValueError(f"{chemin_md} : aucun bloc ```{etiquette}")
    return json.loads(m.group(1))


def lire_format(chemin_md):
    fmt = lire_bloc(chemin_md, "format")
    if fmt.get("type") not in ("json", "lignes"):
        raise ValueError(f"{chemin_md} : type de format inconnu {fmt.get('type')!r}")
    if fmt["type"] == "json":
        for cle, t in fmt.get("champs", {}).items():
            if t not in TYPES_JSON:
                raise ValueError(f"{chemin_md} : type {t!r} inconnu pour {cle!r}")
    else:
        re.compile(fmt["motif"])
    return fmt


def verifier(chemin_fichier, chemin_format):
    """Renvoie la liste des écarts (liste vide = le fichier respecte le format)."""
    fmt = lire_format(chemin_format)
    try:
        with open(chemin_fichier, encoding="utf-8") as f:
            texte = f.read()
    except (OSError, UnicodeDecodeError) as e:
        return [f"illisible : {e}"]

    if fmt["type"] == "json":
        try:
            donnees = json.loads(texte)
        except json.JSONDecodeError as e:
            return [f"JSON invalide : {e}"]
        if not isinstance(donnees, dict):
            return ["la racine JSON doit être un objet"]
        ecarts = []
        for cle, t in fmt.get("champs", {}).items():
            if cle not in donnees:
                ecarts.append(f"champ manquant : {cle}")
            elif isinstance(donnees[cle], bool) and t != "booleen":
                ecarts.append(f"champ {cle} : attendu {t}")
            elif not isinstance(donnees[cle], TYPES_JSON[t]):
                ecarts.append(f"champ {cle} : attendu {t}")
        return ecarts

    lignes = [l for l in texte.splitlines() if l.strip()]
    ecarts = [f"ligne hors motif : {l!r}" for l in lignes if not re.fullmatch(fmt["motif"], l)]
    if len(lignes) < fmt.get("min", 0):
        ecarts.append(f"{len(lignes)} ligne(s), au moins {fmt['min']} attendue(s)")
    return ecarts


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage : python verifier.py <fichier> <formats/nom.md>")
    resultat = verifier(sys.argv[1], sys.argv[2])
    for e in resultat:
        print(e)
    print("OK" if not resultat else "HORS FORMAT")
    sys.exit(0 if not resultat else 1)
