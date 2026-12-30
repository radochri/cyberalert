"""Vérifications des faits : python3 outils/maj_fakenews.py  ->  fakenews.txt

Source : flux RSS public de Faky (RTBF), en français. Seuls le titre, la date et le lien sont repris.
Ligne : date UTC|titre|lien, la plus récente d'abord. Les articles sortis du flux sont conservés, 40 au maximum.
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from zoneinfo import ZoneInfo

from maj_veille import AGENT, analyser

FICHIER = "fakenews.txt"
URL = "https://rss.rtbf.be/article/rss/highlight_rtbf_fact-checking.xml?source=internal"
BASE = "https://www.rtbf.be/article/"
# Pages permanentes de la rubrique, qui ne sont pas des vérifications
EXCLUS = r"rubrique de fact-checking de la RTBF|professeur Faky"


def main():
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, URL], capture_output=True)
    try:
        if fait.returncode:
            raise ValueError(f"curl {fait.returncode}")
        neuves = [l.split("|", 1)[1] for l in analyser(fait.stdout, "k", BASE)]
        if not neuves:
            raise ValueError("aucun article")
    except (ValueError, AttributeError, ET.ParseError) as e:
        sys.exit(f"{URL} illisible ({e}) : fichier précédent conservé")
    try:
        anciennes = [l for l in open(FICHIER, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    except FileNotFoundError:
        anciennes = []
    par_lien = {l.rsplit("|", 1)[1]: l for l in anciennes + neuves if not re.search(EXCLUS, l)}
    lignes = sorted(par_lien.values(), reverse=True)[:40]
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} vérifications")


if __name__ == "__main__":
    main()
