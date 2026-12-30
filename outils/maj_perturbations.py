"""Services perturbés en Belgique : python3 outils/maj_perturbations.py  ->  perturbations.txt

Sources :
- b : Belgium Breach Tracker de Jasper Bernaers (données JSON) : pannes et rançongiciels encore ouverts, 30 jours au plus ; nom, date et lien ;
- i : ITdaily (flux français, néerlandais, anglais) et r : RTBF (flux Info, Belgique, Économie) : titres retenus par mots clés, 5 jours.
Ligne : source|date UTC|texte français|texte anglais|texte néerlandais|lien|lien anglais|lien néerlandais (vides s'ils n'existent pas).
Si une source est illisible, ses lignes précédentes encore valables sont conservées.
"""
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from maj_veille import AGENT, analyser

FICHIER = "perturbations.txt"
TRACKER = "https://jasperbernaers.com/belgium-breach-tracker/"
ITDAILY = {"fr": "https://itdaily.fr/", "en": "https://itdaily.com/", "nl": "https://itdaily.be/"}
RTBF = [f"https://rss.rtbf.be/article/rss/highlight_rtbf_{x}.xml?source=internal" for x in ("info", "info-belgique", "info-economie")]
JOURS = {"b": 30, "i": 5, "r": 5}
QUI = (r"\bbanques?\b|\bbancaires?\b|beobank|nagelmackers|degroof|argenta|belfius|\bkbc\b|\bcbc\b|\bing\b|fortis|crelan|keytrade|\bdelen\b|van breda|europabank|"
       r"itsme|bancontact|payconiq|\bwero\b|bpost|proximus|telenet|\bvoo\b|orange belgi|\bsncb\b|\bstib\b|mutualité|solidaris|helan|partenamut|csam|tax-on-web|myminfin|e-?box|"
       r"hôpita|\bcommunes?\b|\bville d|\bspf\b|fédération wallonie|\bulb\b|\buliège\b|\buclouvain\b")
QUOI = (r"suspen|\bpause\b|hors ligne|hors service|\bpannes?\b|perturb|interromp|interruption|indisponib|inaccessib|à l.arrêt|rétabli|"
        r"cyber ?incident|cyberattaque|cybermenace")


def lire(url):
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, url], capture_output=True)
    if fait.returncode:
        raise ValueError(f"curl {fait.returncode}")
    return fait.stdout


def retenu(titre):
    return bool(re.search(QUI, titre, re.I) and re.search(QUOI, titre, re.I))


def tracker():
    lignes = []
    for i in json.loads(lire(TRACKER + "incidents.json"))["incidents"]:
        nom, ident = re.sub(r"[|<>\n]", " ", i["name"]).strip(), i["id"]
        if i["type"] in ("Disruption", "Ransomware") and i["status"] == "open" and re.fullmatch(r"\d{4}-\d\d-\d\d", i["made_public"]) and re.fullmatch(r"[a-z0-9-]+", ident):
            lignes.append(f"b|{i['made_public']}T11:00Z|{nom}|||{TRACKER}#{ident}||")
    return lignes


def itdaily():
    langues = {}
    for langue, base in ITDAILY.items():
        try:
            langues[langue] = [l.split("|") for l in analyser(lire(base + "feed/"), "i", base)]
        except (ValueError, AttributeError, ET.ParseError) as e:
            if langue == "fr":
                raise
            print(f"::warning::ITdaily {langue} illisible ({e})")
            langues[langue] = []
    # Un même article a la même heure de publication dans les trois langues
    autre = lambda langue, d, n: next((a[n] for a in langues[langue] if a[1] == d), "")
    return [f"i|{d}|{t}|{autre('en', d, 2)}|{autre('nl', d, 2)}|{u}|{autre('en', d, 3)}|{autre('nl', d, 3)}" for _, d, t, u in langues["fr"] if retenu(t)]


def rtbf():
    lignes = {}
    for url in RTBF:
        for _, d, t, u in (l.split("|") for l in analyser(lire(url), "r", "https://www.rtbf.be/article/")):
            if retenu(t):
                lignes[u] = f"r|{d}|{t}|||{u}||"
    return list(lignes.values())


def main():
    try:
        anciennes = [l for l in open(FICHIER, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    except FileNotFoundError:
        anciennes = []
    lignes, lus = {}, 0
    for cle, fonction in (("b", tracker), ("i", itdaily), ("r", rtbf)):
        avant = [l for l in anciennes if l.startswith(cle + "|")]
        try:
            neuves = fonction()
            lus += 1
            if cle != "b":  # les flux de presse ne gardent qu'un jour ou deux
                neuves = avant + neuves
        except (ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as e:
            print(f"::warning::source {cle} illisible ({e})")
            neuves = avant
        limite = (datetime.now(timezone.utc) - timedelta(days=JOURS[cle])).strftime("%Y-%m-%dT%H:%MZ")
        lignes.update({l.split("|")[5]: l for l in neuves if l.count("|") == 7 and l.split("|")[1] >= limite})
    if not lus:
        sys.exit("Aucune source lisible : fichier précédent conservé")
    tri = sorted(lignes.values(), key=lambda l: l.split("|")[1], reverse=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M") + "\n" + "".join(l + "\n" for l in tri))
    print(f"{len(tri)} perturbations, {lus} sources lues")


if __name__ == "__main__":
    main()
