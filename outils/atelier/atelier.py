"""atelier.py : lanceur d'une chaîne d'agents décrite par un contrat (bac-0/architecture.md).

Sous-commandes :
  init      <dossier> <contrat>       crée la racine de séance depuis un contrat
  lancer    <dossier> <étape>         lance une étape (numéro « 01 » ou « 01-role »)
  chaine    <dossier>                 lance toutes les étapes dans l'ordre, arrêt au premier échec
  rapatrier <dossier> <destination>   copie les sorties déclarées dont l'étape est OK

Faux agent (tests sans coût) : la variable d'environnement ATELIER_AGENT remplace
la commande « claude » ; tout le reste du lanceur est identique.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True  # pas de __pycache__ dans la racine de séance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verifier import lire_bloc, lire_format, verifier  # noqa: E402

COLONNES = ["etape", "sortie_attendue", "chemins_ecrits", "cout_usd", "statut", "motif"]
OUTILS_LECTURE = {"Read", "Glob", "Grep"}
OUTILS_ECRITURE = {"Write", "Edit"}
FIN_ENTETE = "<!-- fin de l'en-tête généré -->"


# ---------- contrat ----------

def dossier_etape(etape):
    return f"etapes/{etape['numero']}-{etape['role']}"


def verifier_nom(chemin, etape, seance, norme):
    """Contrôle d'un chemin de sortie contre norme-nommage.md. Renvoie un écart ou None."""
    attendu = dossier_etape(etape) + "/sortie/"
    if not chemin.startswith(attendu) or "/" in chemin[len(attendu):]:
        return f"{chemin} : doit être directement dans {attendu}"
    m = re.fullmatch(norme["fichier"], chemin[len(attendu):])
    if not m:
        return f"{chemin} : nom hors norme"
    if m.group("seance") != seance or m.group("etape") != etape["numero"]:
        return f"{chemin} : le nom doit porter la séance {seance} et l'étape {etape['numero']}"
    return None


def verifier_outil(outil):
    m = re.fullmatch(r"(\w+)(?:\((.*)\))?", outil)
    if not m:
        return f"outil illisible : {outil}"
    nom, motif = m.groups()
    if nom in OUTILS_ECRITURE:
        if not motif or not motif.startswith("sortie/") or ".." in motif:
            return f"outil {outil} : l'écriture n'est permise que dans sortie/"
    elif nom in OUTILS_LECTURE:
        if motif and (motif.startswith(("/", "~")) or ".." in motif):
            return f"outil {outil} : lecture hors du dossier de l'étape"
    else:
        return f"outil {outil} : non autorisé (seuls {sorted(OUTILS_LECTURE | OUTILS_ECRITURE)})"
    return None


def verifier_contrat(contrat, racine):
    """Contrôles faits avant tout lancement (3.2). Renvoie la liste des écarts."""
    try:
        norme = lire_bloc(os.path.join(racine, "norme-nommage.md"), "regle")
    except (OSError, ValueError) as e:
        return [f"norme-nommage.md : {e}"]
    seance = contrat.get("seance")
    etapes = contrat.get("etapes")
    if not seance or not isinstance(etapes, list) or not etapes:
        return ["le contrat doit contenir « seance » et une liste « etapes » non vide"]

    ecarts, sorties, format_du_role, numeros = [], {}, {}, []
    for etape in etapes:
        manque = [c for c in ("numero", "role", "entrees", "sortie", "outils") if c not in etape]
        if manque:
            ecarts.append(f"étape {etape.get('numero', '?')} : champs manquants {manque}")
            continue
        nom = f"{etape['numero']}-{etape['role']}"
        if not re.fullmatch(norme["etape"], nom):
            ecarts.append(f"étape {nom} : nom de dossier hors norme")
        if numeros and etape["numero"] <= numeros[-1]:
            ecarts.append(f"étape {nom} : numéros non croissants")
        numeros.append(etape["numero"])

        formats_cites = [etape["sortie"]["format"]] + [e["format"] for e in etape["entrees"]]
        for f in formats_cites:
            try:
                lire_format(os.path.join(racine, "formats", f + ".md"))
            except (OSError, ValueError, KeyError, re.error) as e:
                ecarts.append(f"étape {nom} : format {f} absent ou illisible ({e})")

        for entree in etape["entrees"]:
            if sorties.get(entree["chemin"]) != entree["format"]:
                ecarts.append(f"étape {nom} : l'entrée {entree['chemin']} ({entree['format']}) "
                              "ne correspond à aucune sortie déclarée plus haut")

        sortie = etape["sortie"]
        ecart = verifier_nom(sortie["chemin"], etape, seance, norme)
        if ecart:
            ecarts.append(f"étape {nom} : {ecart}")
        sorties[sortie["chemin"]] = sortie["format"]

        if format_du_role.setdefault(etape["role"], sortie["format"]) != sortie["format"]:
            ecarts.append(f"rôle {etape['role']} : deux formats de sortie différents")

        ecarts += [f"étape {nom} : {e}" for e in map(verifier_outil, etape["outils"]) if e]
    return ecarts


def charger_contrat(racine):
    chemin = os.path.join(racine, "contrat.json")
    if not os.path.isfile(chemin):
        sys.exit(f"{chemin} introuvable : lancer d'abord « atelier.py init ».")
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


# ---------- brief ----------

def entete_brief(etape, contrat, racine):
    f_sortie = etape["sortie"]["format"]
    entrees = ", ".join(f"entree/{os.path.basename(e['chemin'])} (format {e['format']})"
                        for e in etape["entrees"]) or "aucune"
    with open(os.path.join(racine, "formats", f_sortie + ".md"), encoding="utf-8") as f:
        description = f.read().strip()
    return (f"# Brief : étape {etape['numero']}-{etape['role']} (séance {contrat['seance']})\n"
            "<!-- en-tête généré par atelier.py depuis contrat.json : ne pas modifier -->\n\n"
            f"Tu es dans {dossier_etape(etape)}/. Tu ne vois que ce dossier.\n"
            f"Tes entrées : {entrees}.\n"
            f"Écris exactement sortie/{os.path.basename(etape['sortie']['chemin'])} "
            f"au format {f_sortie}. N'écris rien ailleurs.\n\n"
            f"Format {f_sortie} (source : formats/{f_sortie}.md) :\n\n{description}\n\n"
            f"{FIN_ENTETE}\n")


def ecrire_brief(etape, contrat, racine, corps=None):
    """(Re)génère l'en-tête depuis le contrat ; garde le corps déjà écrit sous l'en-tête."""
    chemin = os.path.join(racine, dossier_etape(etape), "brief.md")
    if corps is None:
        corps = ""
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8") as f:
                corps = f.read().split(FIN_ENTETE, 1)[-1].lstrip("\n")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(entete_brief(etape, contrat, racine) + "\n" + corps)
    return chemin


# ---------- journal et contrôle des fuites ----------

def journaliser(racine, etape, attendu, ecrits, cout, statut, motif):
    chemin = os.path.join(racine, "journal.csv")
    nouveau = not os.path.exists(chemin)
    with open(chemin, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nouveau:
            w.writerow(COLONNES)
        w.writerow([etape, attendu, " | ".join(ecrits), cout, statut, motif])
    print(f"[{statut}] {etape}" + (f" : {motif}" if motif else ""))


def photographier(racine):
    """Empreinte de chaque fichier de la racine de séance (pour détecter les fuites)."""
    etat = {}
    for dossier, _, fichiers in os.walk(racine):
        for nom in fichiers:
            chemin = os.path.join(dossier, nom)
            with open(chemin, "rb") as f:
                etat[os.path.relpath(chemin, racine).replace(os.sep, "/")] = \
                    hashlib.sha256(f.read()).hexdigest()
    return etat


def differences(avant, apres):
    return sorted(c for c in set(avant) | set(apres) if avant.get(c) != apres.get(c))


# ---------- agent ----------

def commande_agent(etape):
    faux = os.environ.get("ATELIER_AGENT")
    if faux:
        base = [a.strip('"') for a in shlex.split(faux, posix=(os.name != "nt"))]
    else:
        base = [shutil.which("claude") or "claude"]
    outils = sorted({re.match(r"\w+", o).group() for o in etape["outils"]})
    # Verrou déterministe (3.6, Q15) : seuls ces outils existent, seuls les motifs
    # du contrat (écriture limitée à sortie/) sont permis, tout le reste est refusé
    # sans question, et les réglages utilisateur ne peuvent rien ajouter.
    return base + ["-p", "--disable-slash-commands", "--output-format", "json",
                   "--restricted", "--strict-mcp-config",
                   "--permission-mode", "dontAsk",
                   "--tools", ",".join(outils),
                   "--allowedTools", *etape["outils"]]


def executer_agent(etape, racine, brief):
    with open(brief, encoding="utf-8") as f:
        texte = f.read()
    proc = subprocess.run(commande_agent(etape), input=texte.encode("utf-8"),
                          cwd=os.path.join(racine, dossier_etape(etape)),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        return json.loads(proc.stdout.decode("utf-8", "replace")).get("total_cost_usd", "")
    except (json.JSONDecodeError, AttributeError):
        return ""


# ---------- sous-commandes ----------

def init(dossier, contrat_src):
    source = os.path.dirname(os.path.abspath(contrat_src))
    with open(contrat_src, encoding="utf-8") as f:
        contrat = json.load(f)
    ecarts = verifier_contrat(contrat, source)
    if ecarts:
        print("Contrat refusé :\n- " + "\n- ".join(ecarts))
        return 1
    if os.path.exists(os.path.join(dossier, "contrat.json")):
        print(f"{dossier} contient déjà un contrat : rien n'est écrasé.")
        return 1
    os.makedirs(dossier, exist_ok=True)
    shutil.copy(contrat_src, os.path.join(dossier, "contrat.json"))
    shutil.copy(os.path.join(source, "norme-nommage.md"), dossier)
    shutil.copytree(os.path.join(source, "formats"), os.path.join(dossier, "formats"))
    ici = os.path.dirname(os.path.abspath(__file__))
    for script in ("atelier.py", "verifier.py"):
        shutil.copy(os.path.join(ici, script), dossier)
    for etape in contrat["etapes"]:
        for sous in ("entree", "sortie"):
            os.makedirs(os.path.join(dossier, dossier_etape(etape), sous), exist_ok=True)
        corps_src = os.path.join(source, "briefs", f"{etape['numero']}-{etape['role']}.md")
        corps = "(consigne de l'étape à écrire sous l'en-tête)\n"
        if os.path.exists(corps_src):
            with open(corps_src, encoding="utf-8") as f:
                corps = f.read()
        ecrire_brief(etape, contrat, dossier, corps)
    with open(os.path.join(dossier, "journal.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(COLONNES)
    print(f"Séance initialisée dans {dossier} ({len(contrat['etapes'])} étapes).")
    return 0


def lancer(dossier, ident):
    contrat = charger_contrat(dossier)
    ecarts = verifier_contrat(contrat, dossier)
    if ecarts:
        journaliser(dossier, ident, "", [], "", "ARRÊT", "contrat invalide : " + " ; ".join(ecarts))
        return False
    etape = next((e for e in contrat["etapes"]
                  if ident in (e["numero"], f"{e['numero']}-{e['role']}")), None)
    if etape is None:
        print(f"Étape inconnue : {ident}")
        return False
    nom, attendu = f"{etape['numero']}-{etape['role']}", etape["sortie"]["chemin"]
    norme = lire_bloc(os.path.join(dossier, "norme-nommage.md"), "regle")

    # Précondition (3.3) : chaque entrée existe et respecte son format, puis copie dans entree/.
    for entree in etape["entrees"]:
        src = os.path.join(dossier, entree["chemin"])
        if not os.path.isfile(src):
            journaliser(dossier, nom, attendu, [], "", "ARRÊT", f"entrée manquante : {entree['chemin']}")
            return False
        hors = verifier(src, os.path.join(dossier, "formats", entree["format"] + ".md"))
        if hors:
            journaliser(dossier, nom, attendu, [], "", "ARRÊT",
                        f"entrée hors format : {entree['chemin']} ({' ; '.join(hors)})")
            return False
        shutil.copy(src, os.path.join(dossier, dossier_etape(etape), "entree"))
    brief = ecrire_brief(etape, contrat, dossier)  # en-tête (3.4)

    avant = photographier(dossier)
    cout = executer_agent(etape, dossier, brief)
    ecrits = differences(avant, photographier(dossier))

    # Postcondition (3.5).
    motifs = []
    chemin_attendu = os.path.join(dossier, attendu)
    if not os.path.isfile(chemin_attendu) or attendu not in ecrits:
        motifs.append(f"fichier manquant : {attendu}")
    else:
        hors = verifier(chemin_attendu, os.path.join(dossier, "formats", etape["sortie"]["format"] + ".md"))
        if hors:
            motifs.append("hors format : " + " ; ".join(hors))
    ecart_nom = verifier_nom(attendu, etape, contrat["seance"], norme)
    if ecart_nom:
        motifs.append("nom hors norme : " + ecart_nom)
    fuites = [c for c in ecrits if not c.startswith(dossier_etape(etape) + "/sortie/")]
    if fuites:
        motifs.append("fuite : " + ", ".join(fuites))
    journaliser(dossier, nom, attendu, ecrits, cout, "ARRÊT" if motifs else "OK", " ; ".join(motifs))
    return not motifs


def chaine(dossier):
    for etape in charger_contrat(dossier)["etapes"]:
        if not lancer(dossier, etape["numero"]):
            print("Chaîne arrêtée.")
            return 1
    print("Chaîne terminée : toutes les étapes sont OK.")
    return 0


def rapatrier(dossier, destination):
    contrat = charger_contrat(dossier)
    statut = {}
    with open(os.path.join(dossier, "journal.csv"), newline="", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            statut[ligne["etape"]] = ligne["statut"]  # la dernière ligne de l'étape fait foi
    os.makedirs(destination, exist_ok=True)
    refus = 0
    for etape in contrat["etapes"]:
        nom, chemin = f"{etape['numero']}-{etape['role']}", etape["sortie"]["chemin"]
        if statut.get(nom) != "OK":
            print(f"non copié : {chemin} (étape {nom} pas OK au journal)")
            refus += 1
            continue
        shutil.copy(os.path.join(dossier, chemin), destination)
        print(f"copié : {chemin} -> {destination}")
    return 1 if refus else 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Lanceur de chaîne d'agents (contrat.json).")
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("init").add_argument("dossier")
    sp.choices["init"].add_argument("contrat")
    sp.add_parser("lancer").add_argument("dossier")
    sp.choices["lancer"].add_argument("etape")
    sp.add_parser("chaine").add_argument("dossier")
    sp.add_parser("rapatrier").add_argument("dossier")
    sp.choices["rapatrier"].add_argument("destination")
    a = p.parse_args()
    if a.cmd == "init":
        return init(a.dossier, a.contrat)
    if a.cmd == "lancer":
        return 0 if lancer(a.dossier, a.etape) else 1
    if a.cmd == "chaine":
        return chaine(a.dossier)
    return rapatrier(a.dossier, a.destination)


if __name__ == "__main__":
    sys.exit(main())
