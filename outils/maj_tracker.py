"""Incidents du Belgium Breach Tracker : python3 outils/maj_tracker.py  ->  tracker.txt

Source : https://jasperbernaers.com/belgium-breach-tracker/ (Jasper Bernaers), données JSON, reprise admise avec un lien vers la page.
Ligne : identifiant|date|nom français|nom d'origine|secteur|statut|personnes|autre volume|types de données|fin du lien FrenchBreaches si l'incident y figure aussi
Statut : c fuite confirmée, o fuite possible, s service perturbé, n sans fuite constatée.
À lancer après maj_fuites.py : les doublons sont recherchés dans fuites.txt (nom proche, 12 jours d'écart au plus).
"""
import json
import re
import subprocess
import sys
import unicodedata
from datetime import date, datetime
from zoneinfo import ZoneInfo

AGENT = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
URL = "https://jasperbernaers.com/belgium-breach-tracker/incidents.json"
FICHIER, FUITES, ECART = "tracker.txt", "fuites.txt", 12
ECART_MEMES = 30  # organisations citées dans MEMES

SECTEURS = {"Retail": "Commerce", "Travel": "Tourisme et loisirs", "Finance": "Finance", "Transport": "Transport", "IT & telecom": "Technologie", "Government": "Secteur public", "Health": "Sante",
            "Education": "Education", "Energy": "Industrie", "Industry": "Industrie", "Services": "Services", "Associations": "Associations", "Media": "Telecom / Media"}
TYPES = {"names": "Noms", "addresses": "Adresses", "email addresses": "Adresses e-mail", "phone numbers": "Numéros de téléphone", "dates of birth": "Dates de naissance", "postcodes": "Codes postaux",
         "national register numbers": "Numéros de registre national", "bank account numbers": "Numéros de comptes bancaires", "ID card data": "Carte d'identité", "ID card numbers": "Numéros de carte d'identité",
         "passwords": "Mots de passe", "health data": "Données médicales et de santé", "order details": "Références de commandes", "travel or booking details": "Réservations", "documents": "Documents",
         "shared files": "Fichiers partagés", "photos": "Photos", "usernames": "Noms d'utilisateur", "job details": "Données professionnelles", "email content": "Contenu d'e-mails", "contact forms": "Formulaires de contact"}
GENS = {"people", "customers", "members", "guests", "member accounts", "pupils and staff"}
UNITES = {"shops": "magasins", "hotels": "hôtels", "contacts": "contacts", "contact forms": "formulaires"}
# Noms anglais du Tracker -> français ; les autres noms sont gardés tels quels
NOMS = {
    "FOD Financiën": "SPF Finances", "Parliament of Wallonia": "Parlement de Wallonie", "AWBB, French-speaking basketball": "AWBB, basket francophone", "LFFS, French-speaking futsal": "LFFS, futsal francophone",
    "TWS, software for recycling centres": "TWS, logiciel de recyparcs", "Inovim, waste collection for IMOG": "Inovim, collecte de déchets pour IMOG", "ZenFactuur and Cashaca": "ZenFacture et Cashaca",
    "Fridges of Delhaize, Carrefour and Spar": "Frigos de Delhaize, Carrefour et Spar", "Institute of Tropical Medicine": "Institut de Médecine Tropicale", "HUB, Brussels University Hospital": "HUB, Hôpital universitaire de Bruxelles",
    "Brussels Regional Public Service": "Service public régional de Bruxelles", "AFPadel, French-speaking padel": "AFPadel, padel francophone", "KBDB, pigeon racing federation": "RFCB, colombophilie", "Albert Heijn and Delhaize": "Albert Heijn et Delhaize",
    "Royal Belgian Chess Federation": "Fédération royale belge des échecs", "Royal Belgian Table Tennis Federation": "Fédération royale belge de tennis de table", "French-speaking Gymnastics Federation": "Fédération francophone de gymnastique",
    "Flemish Department of Mobility (MOW)": "Département flamand de la Mobilité (MOW)", "Fire service Vlaams-Brabant West": "Pompiers du Brabant flamand Ouest", "VUB and Flemish colleges (Canvas)": "VUB et hautes écoles flamandes (Canvas)",
    "ZAS and other hospitals (ChipSoft)": "ZAS et autres hôpitaux (ChipSoft)", "Proximus, external worker": "Proximus, travailleur externe", "bpost, exchange platform": "bpost, plateforme d'échange", "ADIV, military intelligence": "SGRS, renseignement militaire",
    "Proximus and Scarlet, websites": "Proximus et Scarlet, sites web", "Avalon, care home in Buggenhout": "Avalon, maison de repos à Buggenhout", "Brussels Parliament": "Parlement bruxellois", "Carrefour Mobile, Undo and Neibo": "Carrefour Mobile, Undo et Neibo",
    "CPAS and care home of Rebecq": "CPAS et maison de repos de Rebecq", "Public Service of Wallonia (SPW)": "Service public de Wallonie (SPW)", "MyGov.be, FPS Economy and other government sites": "MyGov.be, SPF Économie et autres sites publics",
    "State Security (VSSE)": "Sûreté de l'État (VSSE)", "Muntpunt, library in Brussels": "Muntpunt, bibliothèque à Bruxelles", "Port of Ostend": "Port d'Ostende", "Intersolve gift cards": "Cartes-cadeaux Intersolve",
    "KU Leuven, UAntwerpen, ULiège and UHasselt (Blackboard)": "KU Leuven, UAntwerpen, ULiège et UHasselt (Blackboard)", "OLV Pulhof, Berchem": "OLV Pulhof, Berchem",
}
# Même organisation, noms trop différents pour être rapprochés par mots : (Tracker, FrenchBreaches)
MEMES = [(r"^AVOCATS\.BE", r"Ordre des barreaux"), (r"^ZenFactuur", r"^ZenFacture"), (r"^TWS\b", r"Total Waste"), (r"Tropical Medicine", r"Médecine Tropicale"), (r"^Judo Vlaanderen", r"flamande de judo"),
         (r"Gymnastics Federation", r"francophone de Gymnastique"), (r"^FOD Financiën", r"SPF Finances"), (r"^AG Insurance", r"^AG Insurance"), (r"^Fédération Wallonie-Bruxelles", r"^Fédération Wallonie-Bruxelles")]
# Mots trop courants pour prouver qu'il s'agit de la même organisation
COURANTS = set("""belgium belgique belge belgian belux benelux royal royale federation association francophone french speaking flamande vlaanderen group groupe public service services fps spf fod via and the des les
pour sur site sites websites city ville commune municipality institut institute institution school college hospital hopital university universite bruxelles brussels brabant liege anvers gent gand wallonia wallonie online shop label
insurance support security securities worker external basketball futsal padel judo taekwondo gymnastique software recycling centres orange scientifique mouvement""".split())


def mots(nom):
    nom = unicodedata.normalize("NFD", re.sub(r"\(via [^)]*\)", " ", nom)).encode("ascii", "ignore").decode().lower()
    return {m for m in re.findall(r"[a-z0-9]+", nom) if len(m) > 2 and m not in COURANTS}


def francais(nom):
    if nom in NOMS:
        return NOMS[nom]
    nom = re.sub(r"^Municipality of (?=[AEIOUHÉ])", "Commune d'", nom)
    nom = re.sub(r"^Municipality of ", "Commune de ", nom)
    nom = re.sub(r"^City of (?=[AEIOUHÉ])", "Ville d'", nom)
    return re.sub(r"\bBelgium\b", "Belgique", re.sub(r"^City of ", "Ville de ", nom))


def statut(i):
    if i["data_status"] in ("leaked", "possible"):
        return {"leaked": "c", "possible": "o"}[i["data_status"]]
    if i["type"] in ("Disruption", "Ransomware"):
        return "s"
    return "n" if i["data_status"] == "none" else "o"


def doublon(i, fuites, pris):
    jour, trouve = date.fromisoformat(i["made_public"]), []
    for f in fuites:
        ecart = abs((date.fromisoformat(f[1]) - jour).days)
        meme = any(re.search(a, i["name"]) and re.search(b, f[0], re.I) for a, b in MEMES)
        if f[2] in pris or ecart > (ECART_MEMES if meme else ECART):
            continue
        if meme or mots(i["name"]) & mots(f[0]):
            trouve.append((f[7] == "M", ecart, f[2]))  # une organisation belge prime sur une simple mention
    return min(trouve)[2] if trouve else ""


def convertir(donnees, fuites):
    propre = lambda t: re.sub(r"\s+", " ", re.sub(r"[|<>\n]", " ", t)).strip()
    lignes, pris = [], set()
    for i in sorted(donnees["incidents"], key=lambda i: i["made_public"], reverse=True):
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", i["made_public"] or "") or not re.fullmatch(r"[a-z0-9-]+", i["id"]):
            continue
        d = doublon(i, fuites, pris)
        pris.add(d)
        n = i.get("count") or {}
        gens = str(n["number"]) if n and n["unit"] in GENS else ""
        autre = f"{n['number']:,}".replace(",", "\u00a0") + " " + UNITES[n["unit"]] if n and n["unit"] in UNITES else ""
        lignes.append("|".join([i["id"], i["made_public"], propre(francais(i["name"])), propre(i["name"]), SECTEURS.get(i["sector"], ""), statut(i), gens, autre,
                                ", ".join(TYPES[t] for t in i["data"] if t in TYPES), d]))
    return lignes


def main():
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, URL], capture_output=True)
    try:
        if fait.returncode:
            raise ValueError(f"curl {fait.returncode}")
        fuites = [l.split("|") for l in open(FUITES, encoding="utf-8").read().split("\n") if l.count("|") >= 7]
        lignes = convertir(json.loads(fait.stdout), fuites)
        if len(lignes) < 50:
            raise ValueError("trop peu d'incidents")
    except (ValueError, KeyError, TypeError) as e:
        sys.exit(f"Belgium Breach Tracker illisible ({e}) : fichier précédent conservé")
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} incidents, dont {sum(not l.endswith('|') for l in lignes)} aussi chez FrenchBreaches")


if __name__ == "__main__":
    main()
