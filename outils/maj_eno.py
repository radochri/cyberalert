"""Cyberattaques au Luxembourg, aux Pays-Bas, en Allemagne et au Royaume-Uni : python3 outils/maj_eno.py  ->  eno_lu.txt, eno_nl.txt, eno_de.txt, eno_uk.txt

Source : FM CyberSecurity, « Cyberattacks worldwide », https://fmcybersecurity.com/en/insights/attacks/ (CC BY 4.0, source à citer avec un lien).
Ligne : identifiant|date|organisation|secteur|statut|type d'attaque|résumé en anglais|lien vers l'article d'origine
Statut : c confirmée, x non confirmée. Douze derniers mois. Un pays illisible garde son fichier précédent.
"""
import csv
import io
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

AGENT = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
ICI = ZoneInfo("Europe/Brussels")
PAYS = {"lu": ("lu", 5), "nl": ("nl", 50), "de": ("de", 50), "uk": ("gb", 50)}  # code du fichier source, nombre minimal de lignes attendu
SECTEURS = {"Services": "Services", "Healthcare": "Santé", "Finance": "Finance", "Public sector": "Secteur public", "Education": "Éducation", "IT and technology": "Technologie", "Telecoms": "Télécom / Médias",
            "Media": "Télécom / Médias", "Manufacturing": "Industrie", "Industry": "Industrie", "Energy": "Énergie", "Transport": "Transport", "Retail": "Commerce", "Civil society": "Associations",
            "Legal services": "Services", "Gaming": "Jeux vidéo", "Several sectors": "Plusieurs secteurs"}
TYPES = {"Data breach": "Vol de données", "Data leak": "Fuite de données", "Ransomware": "Rançongiciel", "Denial of service (DDoS)": "DDoS", "Phishing and CEO fraud": "Phishing et fraude",
         "Website defacement": "Site dégradé", "Insider": "Acte interne", "Privacy incident": "Incident vie privée", "State operation": "Opération étatique", "Attack on control systems": "Systèmes industriels"}


def propre(t):
    return re.sub(r"\s+", " ", re.sub(r"[|<>\n\r]", " ", t or "")).replace("’", "'").strip()


def convertir(texte, debut, inconnus):
    lignes = []
    for r in csv.DictReader(io.StringIO(texte.lstrip("\ufeff"))):
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]) or r["date"] < debut or not re.fullmatch(r"[a-z0-9-]+", r["id"]):
            continue
        tags = [t.strip() for t in r["tags"].split(";")]
        secteur = next((SECTEURS[t] for t in tags if t in SECTEURS), "")
        genre = next((TYPES[t] for t in tags if t in TYPES), "")
        inconnus.update(t for t in tags if t not in SECTEURS and t not in TYPES and t != "Not confirmed")
        lien = next((u for u in r["source_urls"].split() if re.fullmatch(r"https?://[^\s\"'<>|]+", u)), "")
        lignes.append("|".join([r["id"], r["date"], propre(r["title"]), secteur, "x" if "Not confirmed" in tags else "c", genre, propre(r["summary"]), lien]))
    return sorted(lignes, key=lambda l: l.split("|")[1], reverse=True)


def main():
    debut, lus, inconnus = f"{datetime.now(ICI) - timedelta(days=365):%Y-%m-%d}", 0, set()
    for pays, (code, mini) in PAYS.items():
        url = f"https://fmcybersecurity.com/data/attacks/c-{code}-en.csv"
        fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "40", "-A", AGENT, url], capture_output=True)
        try:
            if fait.returncode:
                raise ValueError(f"curl {fait.returncode}")
            lignes = convertir(fait.stdout.decode("utf-8"), debut, inconnus)
            if len(lignes) < mini:
                raise ValueError(f"{len(lignes)} incidents seulement")
        except (ValueError, KeyError, csv.Error) as e:
            print(f"::warning::{url} illisible ({e})")
            continue
        with open(f"eno_{pays}.txt", "w", encoding="utf-8") as f:
            f.write("#maj " + datetime.now(ICI).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
        lus += 1
        print(f"{pays} : {len(lignes)} incidents")
        time.sleep(1)
    if not lus:
        sys.exit("FM CyberSecurity illisible : fichiers précédents conservés")
    if "--etiquettes" in sys.argv:
        print("Étiquettes non traduites :", sorted(inconnus))


if __name__ == "__main__":
    main()
