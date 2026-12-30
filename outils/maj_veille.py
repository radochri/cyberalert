"""Actualité cyber : python3 outils/maj_veille.py  ->  veille.txt

Sources : flux RSS publics de ZATAZ (français), SecurityWeek (anglais), ITdaily (français, néerlandais, anglais) et IT-Connect (français). Seuls le titre, la date et le lien sont repris.
Ligne : source (z, s, tf, tn, te ou c)|date UTC|titre|lien. Si un flux est illisible, ses anciennes lignes sont conservées.
"""
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

FICHIER = "veille.txt"
AGENT = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
FLUX = {
    "z": ("https://www.zataz.com/feed/", "https://www.zataz.com/"),
    "s": ("https://www.securityweek.com/feed/", "https://www.securityweek.com/"),
    "tf": ("https://itdaily.fr/feed/", "https://itdaily.fr/"),
    "tn": ("https://itdaily.be/feed/", "https://itdaily.be/"),
    "te": ("https://itdaily.com/feed/", "https://itdaily.com/"),
    "c": ("https://www.it-connect.fr/feed/", "https://www.it-connect.fr/"),
}
MAX = 20


def analyser(xml, cle, base):
    lignes = []
    for i in ET.fromstring(xml).iter("item"):
        titre = html.unescape(re.sub(r"<[^>]*>", " ", i.findtext("title") or ""))
        titre = re.sub(r"\s+", " ", titre.replace("|", "/").replace("<", "").replace(">", "")).strip()
        lien = (i.findtext("link") or "").strip()
        if not titre or not re.fullmatch(re.escape(base) + r"[A-Za-z0-9/_.%-]+", lien):
            continue
        d = datetime.strptime(i.findtext("pubDate").strip(), "%a, %d %b %Y %H:%M:%S %z").astimezone(timezone.utc)
        lignes.append(f"{cle}|{d:%Y-%m-%dT%H:%MZ}|{titre}|{lien}")
    return lignes[:MAX]


def main():
    try:
        anciennes = open(FICHIER, encoding="utf-8").read().split("\n")
    except FileNotFoundError:
        anciennes = []
    lignes, lus = [], 0
    for cle, (url, base) in FLUX.items():
        neuves = []
        fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, url], capture_output=True)
        try:
            if fait.returncode:
                raise ValueError(f"curl {fait.returncode}")
            neuves = analyser(fait.stdout, cle, base)
        except (ValueError, AttributeError, ET.ParseError) as e:
            print(f"::warning::{url} illisible ({e})")
        lus += bool(neuves)
        lignes += neuves or [l for l in anciennes if l.startswith(cle + "|")]
    if not lus:
        sys.exit("Aucun flux lisible : fichier précédent conservé")
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} articles, {lus} flux lus")


if __name__ == "__main__":
    main()
