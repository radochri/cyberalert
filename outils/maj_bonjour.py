"""Fuites recensées par Bonjour la fuite : python3 outils/maj_bonjour.py  ->  bonjour.txt

Source : https://bonjourlafuite.eu.org/ (Aeris), dépôt https://framagit.org/aeris/bonjour-la-fuite, licence MIT.
Ligne, au même format que tracker.txt : ancre de la page|date|nom|nom|(vide)|statut|personnes|autre volume|types de données|fin du lien FrenchBreaches si l'incident y figure aussi
À lancer après maj_fuites.py : les doublons sont recherchés dans fuites_fr.txt (même nom, 12 jours d'écart au plus). Douze derniers mois.
"""
import re
import subprocess
import sys
import tempfile
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

import yaml

from maj_fuites import ICI, PERSONNES, TYPES

DEPOT = "https://framagit.org/aeris/bonjour-la-fuite.git"
FICHIER, FRANCE = "bonjour.txt", "fuites_fr.txt"
ECART, GARDE = 12, 365
# Mots trop courants pour identifier une organisation
COURANTS = set("la le les de du des et en au aux sur pour par the of and france francais francaise groupe group ville mairie commune societe ste sas sa sarl service site".split())
# Même incident, noms trop différents : (Bonjour la fuite, FrenchBreaches)
MEMES = [(r"plan cadastral|cadastre", r"^Cadastre"), (r"^ANTS$", r"\(ANTS\)"), (r"^Tim ?h[ôo]tel le louvre", r"^Timhotel Le Louvre"), (r"Abbatiale B[ée]no", r"Abbatiale B[ée]no")]


def propre(t):
    return re.sub(r"\s+", " ", re.sub(r"[|<>\n]", " ", str(t or "")).replace("’", "'")).strip()


def mots(nom):
    nom = re.sub(r"\([^)]*\)", " ", nom)
    nom = unicodedata.normalize("NFD", nom).encode("ascii", "ignore").decode().lower()
    return {m for m in re.findall(r"[a-z0-9]+", nom) if len(m) > 1 and m not in COURANTS}


def types(donnees):
    vus = []
    for d in donnees or []:
        t = propre(d).rstrip(" .;")
        t = next((v for r, v in TYPES if re.search(r, t, re.I)), t.replace(",", " et"))
        t = t[:1].upper() + t[1:]
        if 2 < len(t) <= 60 and t not in vus:
            vus.append(t)
    return ", ".join(vus[:12])


def volume(v):
    v = propre(v)
    m = re.search(r"(\d{1,3}(?:[ .\u00a0\u202f]\d{3})+|\d+(?:[.,]\d+)?)\s*(millions?|milliers|milliards?)?\s*(?:d'|de |des )?(?:" + PERSONNES + r"|agents|adh[ée]rents|personnels)", v, re.I)
    if not m or re.search(r"\d\s*(?:à|-)\s*\d", v):
        return "", v[:40]
    n = m[1]
    n = re.sub(r"[ .\u00a0\u202f]", "", n) if re.search(r"[ .\u00a0\u202f]\d{3}", n) else n.replace(",", ".")
    fois = {"millier": 1e3, "million": 1e6, "milliard": 1e9}.get((m[2] or "").lower().rstrip("s"), 1)
    return str(int(round(float(n) * fois))), ""


def doublon(nom, jour, fuites, pris):
    a, trouve = mots(nom), []
    for f in fuites:
        b, ecart = mots(f[0]), abs((date.fromisoformat(f[1]) - jour).days)
        if f[2] in pris or ecart > ECART:
            continue
        petit = min(a, b, key=len)
        if any(re.search(x, nom, re.I) and re.search(y, f[0], re.I) for x, y in MEMES) or (petit and a == b):
            trouve.append((0, ecart, f[2]))
        elif petit and petit <= (a | b) and (a <= b or b <= a) and (len(petit) > 1 or ecart <= 3):
            trouve.append((1, ecart, f[2]))
    return min(trouve)[2] if trouve else ""


def convertir(dossier, fuites):
    debut, pris, incidents, lignes = datetime.now(ICI).date() - timedelta(days=GARDE), set(), [], []
    for f in sorted(Path(dossier).glob("*.yml"), reverse=True):
        try:
            d = yaml.safe_load(f.read_text(encoding="utf-8"))
            jour = d["date"] if isinstance(d["date"], date) else date.fromisoformat(str(d["date"]))
            ancre = re.sub(r"[|<>\n]", "", f"{d['processor']}-{jour}")
            if jour > datetime.now(ICI).date() + timedelta(days=1):
                jour = jour.replace(year=jour.year - 1)  # année mal saisie à la source
            if debut <= jour <= datetime.now(ICI).date() and propre(d["processor"]) not in ("", "Bonjour la fuite"):
                incidents.append((jour, ancre, d))
        except (yaml.YAMLError, KeyError, TypeError, ValueError) as e:
            print(f"::warning::{f.name} ignoré ({type(e).__name__})")
    for jour, ancre, d in sorted(incidents, key=lambda x: x[0], reverse=True):
        nom, via = propre(d["processor"]), propre(d.get("subcontractor"))
        s = doublon(nom, jour, fuites, pris)
        pris.add(s)
        n, autre = volume(d.get("volume"))
        affiche = nom + (f" (via {via})" if via else "")
        lignes.append("|".join([ancre, str(jour), affiche, affiche, "", "r" if d.get("status") in ("claimed", "untrusted") else "c", n, autre, types(d.get("data")), s]))
    return lignes


def main():
    with tempfile.TemporaryDirectory() as t:
        try:  # seul le dossier leaks est téléchargé, sans les images
            subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", DEPOT, t + "/d"], check=True, timeout=180)
            subprocess.run(["git", "-C", t + "/d", "sparse-checkout", "set", "leaks"], check=True, timeout=180)
            fuites = [l.split("|") for l in open(FRANCE, encoding="utf-8").read().split("\n") if l.count("|") == 7]
            lignes = convertir(t + "/d/leaks", fuites)
            if len(lignes) < 50:
                raise ValueError("trop peu d'incidents")
        except (subprocess.SubprocessError, OSError, ValueError) as e:
            sys.exit(f"Bonjour la fuite illisible ({e}) : fichier précédent conservé")
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ICI).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} incidents, dont {sum(not l.endswith('|') for l in lignes)} aussi chez FrenchBreaches")


if __name__ == "__main__":
    main()
