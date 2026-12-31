"""Vérifications des faits : python3 outils/maj_fakenews.py  ->  fakenews.txt

Sources : flux RSS publics de Faky (f, RTBF) et des Surligneurs (l), en français. Seuls le titre, la date et le lien sont repris.
Ligne : source|date UTC|titre|lien, la plus récente d'abord. Les articles sortis du flux sont conservés, dans la limite de MAX par source.
Si un flux est illisible, ses anciennes lignes sont conservées.
Au premier passage des Surligneurs, les pages précédentes du flux sont lues une seule fois, pour couvrir cinq mois.
"""
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from maj_veille import AGENT, analyser

FICHIER = "fakenews.txt"
SOURCES = {
    "f": ("https://rss.rtbf.be/article/rss/highlight_rtbf_fact-checking.xml?source=internal", "https://www.rtbf.be/article/"),
    "l": ("https://lessurligneurs.eu/feed/", "https://lessurligneurs.eu/"),
}
MAX = {"f": 40, "l": 300}
# Pages permanentes de la rubrique Faky, qui ne sont pas des vérifications
EXCLUS = r"rubrique de fact-checking de la RTBF|professeur Faky"


def lire(cle, url, base):
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, url], capture_output=True)
    if fait.returncode:
        raise ValueError(f"curl {fait.returncode}")
    lignes = [l for l in analyser(fait.stdout, cle, base) if not re.search(EXCLUS, l)]
    if not lignes:
        raise ValueError("aucun article")
    return lignes


def main():
    try:
        anciennes = [l for l in open(FICHIER, encoding="utf-8").read().split("\n") if l.count("|") == 3]
    except FileNotFoundError:
        anciennes = []
    lignes, lus = [], 0
    for cle, (url, base) in SOURCES.items():
        connues, neuves = [l for l in anciennes if l.startswith(cle + "|")], []
        try:
            neuves = lire(cle, url, base)
            lus += 1
            if cle == "l" and not connues:
                debut = f"{datetime.now(timezone.utc) - timedelta(days=155):%Y-%m-%d}"
                for page in range(2, 41):
                    if neuves[-1].split("|")[1] < debut:
                        break
                    time.sleep(3)
                    neuves += lire(cle, f"{url}?paged={page}", base)
        except (ValueError, AttributeError, ET.ParseError) as e:
            print(f"::warning::{url} illisible ({e})")
        par_lien = {l.rsplit("|", 1)[1]: l for l in connues + neuves}
        lignes += sorted(par_lien.values(), reverse=True)[:MAX[cle]]
    if not lus:
        sys.exit("Aucun flux lisible : fichier précédent conservé")
    lignes.sort(key=lambda l: l.split("|")[1], reverse=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} vérifications, {lus} flux lus")


if __name__ == "__main__":
    main()
