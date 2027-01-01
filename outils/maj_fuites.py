"""Fuites de données : python3 outils/maj_fuites.py  ->  fuites.txt (Belgique) et fuites_fr.txt (France)

Source : flux RSS public de FrenchBreaches (https://frenchbreaches.com/feed.xml ; /api/, /data/ et /r/ sont exclus par robots.txt).
Ligne : titre|date|fin du lien|secteur|statut|personnes|autre volume|types de données (M : simple mention de la Belgique)
Le script ajoute les nouveaux incidents et passe un statut « revendiquée » à « confirmée » ; il ne supprime jamais de ligne.
fuites_fr.txt a le même format, mais ne garde que GARDE jours et MAX_FR lignes : la base complète reste chez FrenchBreaches.
"""
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

FICHIER, FICHIER_FR = "fuites.txt", "fuites_fr.txt"
GARDE, MAX_FR = 90, 1500
FLUX = "https://frenchbreaches.com/feed.xml"
LIEN = "https://frenchbreaches.com/alertes/"
AGENT = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
ICI = ZoneInfo("Europe/Brussels")
RECUL = 2  # jours relus avant la dernière vérification

VILLES = r"bruxelles|bruxellois|li[èe]ge\b|li[ée]geois|\bnamur|charleroi|\banvers|\bgand\b|louvain|\bbruges\b|hainaut|herstal|hasselt|malines|courtrai"
PAYS = r"belgi|\bbelges?\b|\bbelgo|benelux|\bbelux|walloni|\bwallon|flandre|\bflamand"
BELGE = PAYS + "|" + VILLES
# FrenchBreaches traite surtout de la France : un incident y est français sauf s'il est belge ou présenté comme étranger
FRANCE = r"\bfran[çc]ais|\bfrance\b|hexagon"
ETRANGER = r"\bsuisses?\b|lausanne|gen[èe]ve|zurich|n[ée]erland|pays-bas|allemand|allemagne|espagn|\bitalien|\bitalie\b|luxembourg|am[ée]ricain|[ée]tats-unis|britanni|royaume-uni|canad|qu[ée]bec|portug|polon|autrich|su[ée]d|danois|norv[ée]g|irland|isra[ée]l|japon|chinois|\bchine\b|cor[ée]en|indien|br[ée]sil|austral|maroc|tunisi|alg[ée]ri|russe|turc|turquie"
# Organisations étrangères que le texte ne signale pas assez clairement
HORS_FRANCE = r"^(?:goudwisselkantoor|magic-pass|le-temps)-"
# Une liste sans aucun de ces mots n'énumère pas des données (filiales, sites touchés…)
DONNEES = r"\bnoms?\b|pr[ée]nom|adresse|mail|t[ée]l[ée]phone|num[ée]ro|naissance|iban|bancaire|donn[ée]es|identit|identifiant|mots? de passe|carte|commande|contrat|m[ée]dical|sant[ée]|compte|coordonn|document|photo|facture|postal"
CONTENU = "{http://purl.org/rss/1.0/modules/content/}encoded"

SECTEURS = [
    ("Sante", r"h[ôo]pita|clinique|\bsant[ée]\b|mutualit|mutuelle|m[ée]dic|pharmac|laboratoire|patients?\b"),
    ("Education", r"\b[ée]coles?\b|universit|[ée]tudiant|enseignement|scolaire|\bcoll[èe]ge\b|haute [ée]cole"),
    ("Finance", r"banque|assuranc|\bcr[ée]dit|fintech|courtier|comptab|secr[ée]tariat social"),
    ("Telecom / Media", r"op[ée]rateur (?:t[ée]l[ée]|mobile)|t[ée]l[ée]com|journal|m[ée]dias?\b|presse|t[ée]l[ée]vision|radio|streaming"),
    ("Secteur public", r"minist[èe]re|commune|\bspf\b|service public|administration|f[ée]d[ée]ration|\bville de|r[ée]gion|police|parti politique|membres du parti|mandataire|zone de secours|asbl"),
    ("Transport", r"transport|a[ée]rien|a[ée]roport|train|ferroviaire|logistique|colis|postal"),
    ("Technologie", r"[ée]diteur de logiciels?|\bsaas\b|h[ée]bergeur|h[ée]bergement (?:web|de sites)|prestataire informatique|services informatiques"),
    ("Industrie", r"industri|[ée]nergies?\b|usine|fabric|construction|chimi|automobile"),
    ("Commerce", r"boutique|magasins?\b|\benseigne|e-commerce|vente en ligne|restaurants?\b|h[ôo]tels?\b|supermarch|grande distribution|carte de fid[ée]lit"),
]
# Formulation du flux -> formulation déjà traduite par la page
TYPES = [
    (r"^noms?,? (?:et )?pr[ée]noms?$|^pr[ée]noms? et noms?$|^noms? complets?$", "Noms et prénoms"), (r"^noms?(?: de famille)?$", "Noms"), (r"^pr[ée]noms?$", "Prénoms"),
    (r"^adresses? (?:e-?mails?|[ée]lectroniques?|mails?|courriel)(?: personnelles?| des clients)?$|^e-?mails?$", "Adresses e-mail"),
    (r"^adresses? (?:e-?mails?|[ée]lectroniques?) professionnelles?$", "Adresse e-mail professionnelle"),
    (r"^adresses? (?:postales?|physiques?)(?: compl[èe]tes?)?$", "Adresses postales"), (r"^adresses?$", "Adresses"),
    (r"^(?:num[ée]ros? de )?t[ée]l[ée]phones?(?: portables?| mobiles?| fixes?)?$", "Numéros de téléphone"), (r"^dates? de naissance$", "Dates de naissance"),
    (r"registre national", "Numéros de registre national"), (r"\bibans?\b", "IBAN"), (r"^coordonn[ée]es bancaires$", "Coordonnées bancaires"),
    (r"^num[ée]ros? de comptes?(?: bancaires?)?$", "Numéros de comptes bancaires"), (r"cartes? d'identit[ée]", "Carte d'identité"),
    (r"^mots? de passe.*(?:hach|chiffr|hash)", "Mots de passe hachés"), (r"^mots? de passe", "Mots de passe"), (r"^adresses? ip$", "Adresse IP"),
    (r"^codes? postaux|^code postal$", "Codes postaux"), (r"^factures?$", "Factures"), (r"^contrats?$", "Contrats"), (r"^num[ée]ros? de clients?$", "Numéros de client"),
    (r"^num[ée]ros? de tva$", "Numéros de TVA"), (r"^donn[ée]es (?:m[ée]dicales|de sant[ée]).*", "Données médicales et de santé"),
    (r"^(?:historiques?|d[ée]tails?|r[ée]f[ée]rences?) des? commandes?$", "Références de commandes"), (r"^produits achet[ée]s$", "Produits achetés"),
]
PERSONNES = r"personnes|clients?|usagers|utilisateurs|abonn[ée]s|membres|comptes|citoyens|patients|[ée]tudiants|[ée]l[èe]ves|salari[ée]s|employ[ée]s|collaborateurs|affili[ée]s|licenci[ée]s|internautes|joueurs|voyageurs|assur[ée]s|donateurs|victimes|avocats"


def texte(brut):
    """Texte brut sur une ligne, sans balise ni séparateur."""
    t = re.sub(r"<[^>]*>", " ", brut or "")
    t = html.unescape(t).replace("|", "/").replace("<", "").replace(">", "").replace("’", "'")
    return re.sub(r"\s+", " ", t).strip()


def analyser(xml):
    articles = []
    for i in ET.fromstring(xml).iter("item"):
        lien = (i.findtext("link") or "").strip()
        if not re.fullmatch(re.escape(LIEN) + r"[a-z0-9-]+", lien):
            continue
        c = i.findtext(CONTENU) or ""
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", c, re.S)
        chapeau = re.search(r"<strong>(.*?)</strong>", c, re.S)
        articles.append({
            "t": texte(i.findtext("title")), "s": lien[len(LIEN):], "q": (i.findtext("category") or "").strip().lower(), "c": c,
            "d": datetime.strptime(i.findtext("pubDate").strip(), "%a, %d %b %Y %H:%M:%S %z").astimezone(ICI),
            "tete": texte((h1[1] if h1 else "") + " . " + (chapeau[1] if chapeau else "") + " . " + (i.findtext("description") or "")), "corps": texte(c),
        })
    return articles


def belge(a):
    """« o » : organisation belge ; « m » : simple mention ; None : sans lien."""
    if re.search(BELGE, a["t"], re.I):
        return "o"
    if not re.search(BELGE, a["tete"], re.I) and not re.search(PAYS, a["corps"], re.I):
        return None  # une ville citée en passant (« bureaux à Paris et Bruxelles ») ne suffit pas
    if re.search(r"\bfran[çc]ais|\bfrance\b|\bsuisse|\bn[ée]erlandais|luxembourg", a["tete"], re.I):
        return "m"
    slug = re.search(r"belgi|belge|benelux|wallon|bruxelles|flandre", a["s"])
    return "o" if slug or re.search(BELGE, a["tete"], re.I) or len(re.findall(BELGE, a["corps"], re.I)) >= 4 else "m"


def types(a):
    """Première liste de l'article qui suit une phrase ou un titre annonçant des données."""
    for m in re.finditer(r"<ul[^>]*>(.*?)</ul>", a["c"], re.S):
        avant = texte(a["c"][max(0, m.start() - 700):m.start()])[-260:]
        if not re.search(r"donn[ée]es|informations|[ée]l[ée]ments", avant, re.I) or re.search(r"recommand|conseil|risque|pourraient|vigilan|mesures", avant[-160:], re.I):
            continue
        vus = []
        for li in re.findall(r"<li[^>]*>(.*?)</li>", m[1], re.S):
            t = re.sub(r"^(?:(?:les?|la|des|du|de|leurs?|certain(?:e?s)?)\s+|[ld]')", "", texte(li).rstrip(" .;,"), flags=re.I)
            t = re.sub(r"\s*\([^)]*\)", "", t).replace(",", " et")
            t = re.sub(r"\s+(?:dans certains cas|pour certains?.*|le cas échéant)$", "", t, flags=re.I)
            t = t[:1].upper() + t[1:]
            if not 2 < len(t) <= 60 or re.search(r"\d{2}|^environ\b", t, re.I):
                continue
            t = next((v for r, v in TYPES if re.search(r, t, re.I)), t)
            if t not in vus:
                vus.append(t)
        if any(re.search(DONNEES, v, re.I) for v in vus):
            return ", ".join(vus[:12])
    return ""


def personnes(a):
    forts = " . ".join(texte(s) for s in re.findall(r"<strong>(.*?)</strong>", a["c"], re.S)[1:6])
    for zone in (a["tete"], forts):
        m = re.search(r"(?<![\d.,])(\d{1,3}(?:[ .\u00a0\u202f]\d{3})+|\d+(?:,\d+)?)\s*(millions?|milliers)?\s*(?:d'|de |des )?(?:anciens? |nouveaux )?(?:" + PERSONNES + r")\b", zone, re.I)
        if m:
            n = float(re.sub(r"[ .\u00a0\u202f]", "", m[1]).replace(",", "."))
            n = int(n * (1e6 if (m[2] or "").lower().startswith("million") else 1e3 if m[2] else 1))
            if n >= 20:
                return str(n)
    return ""


def secteur(a):
    for s, r in SECTEURS:  # le nom de l'organisation prime
        if re.search(r, a["t"], re.I):
            return s
    zone = " ".join([a["t"], a["tete"], a["tete"], a["corps"][:2500]])
    notes = sorted(((len(re.findall(r, zone, re.I)), s) for s, r in SECTEURS), reverse=True)
    return notes[0][1] if notes[0][0] >= 2 and notes[0][0] > notes[1][0] else ""  # vide plutôt que faux


STATUTS = {"confirmed": "c", "confirmed_provider": "c", "potential_provider": "p"}


def ligne(a, lien):
    return "|".join([a["t"], a["d"].strftime("%Y-%m-%d"), a["s"], secteur(a), STATUTS.get(a["q"], "r"), personnes(a), "", "M" if lien == "m" else types(a)])


def fusionner(actuel, articles):
    lignes = actuel.strip().split("\n")
    m = re.match(r"#maj (\d\d/\d\d/\d{4}) à (\d\d:\d\d)$", lignes[0])
    if not m:
        raise ValueError("ligne #maj illisible")
    depuis = datetime.strptime(m[1] + m[2], "%d/%m/%Y%H:%M").replace(tzinfo=ICI) - timedelta(days=RECUL)
    lignes = lignes[1:]
    rang = {l.split("|")[2]: n for n, l in enumerate(lignes)}
    neuves, confirmees = [], 0
    for a in articles:
        if a["s"] in rang:
            c = lignes[rang[a["s"]]].split("|")
            if c[4] != "c" and STATUTS.get(a["q"]) == "c":
                c[4] = "c"
                lignes[rang[a["s"]]] = "|".join(c)
                confirmees += 1
        elif a["d"] >= depuis and (b := belge(a)):
            neuves.append(ligne(a, b))
    return neuves + lignes, len(neuves), confirmees


def francais(a):
    if belge(a) == "o" or re.search(HORS_FRANCE, a["s"]):
        return False
    return bool(re.search(FRANCE, a["tete"], re.I)) or not re.search(ETRANGER, a["tete"], re.I)


def actualiser_france(articles):
    try:
        anciennes = [l for l in open(FICHIER_FR, encoding="utf-8").read().split("\n") if l.count("|") == 7]
    except FileNotFoundError:
        anciennes = []
    par_lien = {l.split("|")[2]: l for l in anciennes}
    for a in articles:
        if francais(a):
            c = ligne(a, "o").split("|")
            c[3] = ""  # secteur deviné trop souvent faux pour la France : non repris
            par_lien[a["s"]] = "|".join(c)
    debut = (datetime.now(ICI) - timedelta(days=GARDE)).strftime("%Y-%m-%d")
    lignes = sorted((l for l in par_lien.values() if l.split("|")[1] >= debut and not re.search(HORS_FRANCE, l.split("|")[2])), key=lambda l: l.split("|")[1], reverse=True)[:MAX_FR]
    with open(FICHIER_FR, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ICI).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"France : {len(lignes)} incidents sur {GARDE} jours")


def main():
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "60", "-A", AGENT, FLUX], capture_output=True)
    try:  # en cas d'échec, l'heure affichée ne doit pas annoncer une vérification qui n'a pas eu lieu
        if fait.returncode:
            raise ValueError(f"curl {fait.returncode}")
        articles = analyser(fait.stdout)
        if len(articles) < 10:
            raise ValueError("flux trop court")
        lignes, neuves, confirmees = fusionner(open(FICHIER, encoding="utf-8").read(), articles)
    except (ValueError, TypeError, AttributeError, ET.ParseError) as e:
        sys.exit(f"Flux FrenchBreaches illisible ({e}) : fichier précédent conservé")
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write("#maj " + datetime.now(ICI).strftime("%d/%m/%Y à %H:%M") + "\n" + "\n".join(lignes) + "\n")
    print(f"{neuves} incident(s) ajouté(s), {confirmees} confirmé(s), {len(articles)} articles lus")
    actualiser_france(articles)


if __name__ == "__main__":
    main()
