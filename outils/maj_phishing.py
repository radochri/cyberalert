"""Campagnes de phishing en Belgique : python3 outils/maj_phishing.py  ->  phishing.txt

Sources : flux RSS publics de Safeonweb et des communiqués fédéraux news.belgium.be (FR, NL, EN).
Le flux de la Police fédérale refuse les accès depuis GitHub (constaté le 29/12/2026) : ses alertes s'ajoutent à la main.
Ligne : date|nom utilisé|canal|scénario|thème|source|lien|titre anglais|titre néerlandais (les deux derniers facultatifs)
Le script ajoute des lignes ou précise un lien ; il n'en supprime jamais et ne modifie pas un texte rédigé à la main.
"""
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from zoneinfo import ZoneInfo

FICHIER = "phishing.txt"
# nom affiché, adresse du flux, début des liens, tri strict (flux généraliste)
FLUX = [
    ("Safeonweb", "https://safeonweb.be/{}/rss", "https://safeonweb.be/", False),
    ("news.belgium.be", "https://news.belgium.be/{}/feeds/all", "https://news.belgium.be/fr/", True),
]
ALERTE = r"attention|gare aux?|méfi|vigilan|avertissement|mise en garde|messages?|mails?|\bsms\b|appels?|phishing|hame[çc]onn|arnaque|au nom d"
AGENT = "CyberAlert.be (+https://github.com/radochri/cyberalert)"

ARNAQUE = r"\bfaux\b|\bfausses?\b|arnaqu|escro[cq]|fraud|phishing|hame[çc]onn|smishing|quishing|usurp|imit(?:er|ent|e)\b|pi[èe]ge|suspects?\b"
# Bilans, campagnes de sensibilisation et enquêtes judiciaires : ce ne sont pas des campagnes de phishing
EXCLUS = r"centre pour la cybers|\bCCB\b|campagne(?! (?:de |d')(?:phishing|hame|faux|fausses|fraud|arnaque))|millions? de|statisti|liste des|arrest|arrêt[ée]|interpell|condamn|démantel|perquisition|enquête|procès|podcast|webinaire"

# Premier motif trouvé dans le titre, puis dans le résumé
NOMS = [
    (r"itsme", "itsme"), (r"e-?box", "e-Box"), (r"just-?on-?web", "Just-on-web (SPF Justice)"),
    (r"spf finances|imp[ôo]ts|avertissement-extrait|remboursement fiscal", "SPF Finances"),
    (r"spf [ée]conomie", "SPF Économie"), (r"spf justice", "SPF Justice"), (r"onss", "ONSS"), (r"mutu(?:alit|elle)", "Mutualités"),
    (r"card ?stop", "Card Stop"), (r"fraudstop", "Fraudstop"), (r"safeonweb", "Safeonweb"), (r"pluxee", "Pluxee"), (r"edenred", "Edenred"),
    (r"bpost", "bpost"), (r"proximus", "Proximus"), (r"telenet", "Telenet"), (r"\borange\b", "Orange"), (r"\bvoo\b", "VOO"),
    (r"engie", "Engie"), (r"luminus", "Luminus"), (r"fluvius", "Fluvius"), (r"\bores\b", "ORES"), (r"\bsncb\b", "SNCB"),
    (r"argenta", "Argenta"), (r"belfius", "Belfius"), (r"\bkbc\b", "KBC"), (r"\bcbc\b", "CBC"), (r"\bing\b", "ING"), (r"bnp|fortis", "BNP Paribas Fortis"),
    (r"delhaize", "Delhaize"), (r"colruyt", "Colruyt"), (r"carrefour", "Carrefour"), (r"\blidl\b", "Lidl"), (r"\baldi\b", "Aldi"), (r"\bikea\b", "IKEA"), (r"bol\.com", "bol.com"),
    (r"amazon", "Amazon"), (r"vinted", "Vinted"), (r"2ememain|deuxi[èe]me main", "2ememain"), (r"netflix", "Netflix"), (r"paypal", "PayPal"),
    (r"microsoft", "Microsoft"), (r"google", "Google"), (r"facebook|\bmeta\b", "Facebook"), (r"instagram", "Instagram"), (r"booking", "Booking.com"),
    (r"patron|directeur|\bCEO\b|votre direction", "Votre direction"), (r"h[ôo]tel", "Hôtels"),
    (r"colis|livraison|paquet", "Services de livraison"), (r"pellets|bois de chauffage", "Vendeurs de pellets et de bois"),
    (r"climatiseur", "Boutiques de climatiseurs"), (r"recouvrement|huissier", "Société de recouvrement"), (r"fournisseur|facture", "Fournisseurs"),
    (r"polici|police", "Police"), (r"banque|bancaire", "Banques"), (r"amende", "Amendes routières"), (r"concours|vote", "Concours de vote"),
    (r"investissement|crypto", "Offres d'investissement"), (r"emploi|recrut", "Offres d'emploi"), (r"boutique|webshop|magasin", "Boutiques en ligne"),
    (r"[ée]nergie|panneaux solaires", "Fournisseurs d'énergie"), (r"parking|borne", "Bornes et parkings"),
]
THEMES = [
    (r"itsme|identit[ée] num[ée]rique|e-?box", "Identité numérique"), (r"polici|police|amende|justice", "Police et justice"),
    (r"\bspf\b|imp[ôo]ts|\bonss\b|commune|mutu|pension|prime|fiscal", "Service public"), (r"colis|livraison|bpost|paquet", "Livraison"),
    (r"h[ôo]tel|r[ée]servation|voyage|vacances|\bsncb\b|booking", "Voyage"), (r"patron|directeur|entreprise|facture|recouvrement|pluxee|edenred|employeur|onss", "Entreprise"),
    (r"banque|bancaire|virement|card ?stop|carte|investissement|crypto|paypal|argenta|belfius|\bkbc\b|\bing\b|fortis", "Banque"),
    (r"facebook|instagram|concours|vote|r[ée]seaux sociaux|tiktok", "Réseaux sociaux"),
    (r"boutique|webshop|offre|achat|command|pellets|r[ée]duction|magasin|vinted|delhaize|lidl|colruyt|amazon", "Commerce"),
]
CANAUX = [
    ("WhatsApp", r"whatsapp"), ("E-mail", r"(?<!adresses )(?<!adresse )(?<!e-)\b(?:e-?)?mails?\b|courriels?"), ("SMS", r"\bsms\b"),
    ("Téléphone", r"\bappels?\b(?! whatsapp)|appels? t[ée]l[ée]phon|au t[ée]l[ée]phone|t[ée]l[ée]phoniq"),
    ("Site web", r"sites? (?:web|internet)|boutiques? en ligne|webshop|publicit"), ("QR code", r"\bqr\b"), ("Réseaux sociaux", r"r[ée]seaux sociaux|facebook|instagram|tiktok"),
]


def texte(brut):
    """Texte brut sur une ligne, sans balise ni séparateur."""
    t = html.unescape(html.unescape(brut or ""))
    t = re.sub(r"<[^>]*>", " ", t).replace("|", "/").replace("<", "").replace(">", "")
    return re.sub(r"\s+", " ", t.replace("’", "'")).strip()


def titre(t):
    t = re.sub(r"^(attention|avertissement|alerte|opgelet|let op|warning|beware|caution)\s*[:!]\s*", "", t, flags=re.I).rstrip(" !.")
    return t[:1].upper() + t[1:]


def jour(brut):
    return datetime.strptime(brut.strip(), "%a, %d %b %Y %H:%M:%S %z").astimezone(ZoneInfo("Europe/Brussels")).strftime("%Y-%m-%d")


def lire(url):
    fait = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", "-A", AGENT, url], capture_output=True)
    if fait.returncode:
        raise OSError(f"{url} illisible (curl {fait.returncode})")
    return analyser(fait.stdout)


def analyser(xml):
    lignes = []
    for i in ET.fromstring(xml).iter("item"):
        val = lambda n: i.findtext(n) or ""
        lignes.append({"t": texte(val("title")), "r": texte(val("description"))[:700], "u": val("link").strip(), "p": val("pubDate").strip(), "j": jour(val("pubDate"))})
    return lignes


def premier(regles, *textes, defaut):
    for t in textes:
        for motif, valeur in regles:
            if re.search(motif, t, re.I):
                return valeur
    return defaut


def retenu(t, strict=False):
    return bool(re.search(ARNAQUE, t, re.I)) and not re.search(EXCLUS, t, re.I) and (not strict or bool(re.search(ALERTE, t, re.I)))


def ligne(x, source, autres):
    canaux = [n for n, m in CANAUX if re.search(m, x["t"] + " " + x["r"], re.I)][:2]
    champs = [x["j"], premier(NOMS, x["t"], x["r"], defaut="Non précisé"), " et ".join(canaux) or "Non précisé", titre(x["t"]),
              premier(THEMES, x["t"], x["r"], defaut="Autre"), source, x["u"]]
    # Même date de publication à la seconde près : même article dans l'autre langue
    trad = [[titre(a["t"]) for a in liste if a["p"] == x["p"]] for liste in autres]
    if any(len(t) == 1 for t in trad):
        champs += [t[0] if len(t) == 1 else "" for t in trad]
    return "|".join(champs)


def fusionner(actuel, lus):
    """lus : pour chaque flux lisible, (source, début des liens, strict, [articles fr, en, nl])."""
    lignes = [l for l in actuel.strip().split("\n") if l and not l.startswith("#")]
    ajouts = 0
    for source, base, strict, (fr, en, nl) in lus:
        for x in fr:
            if not retenu(x["t"], strict) or not re.match(re.escape(base) + r"[^\s|<>\"]+$", x["u"]) or any(x["u"] == l.split("|")[6] for l in lignes):
                continue
            # Déjà saisi à la main pour ce jour : seul un lien général est précisé
            memes = [n for n, l in enumerate(lignes) if l.split("|")[0] == x["j"] and l.split("|")[5] == source and "/fr/" not in l.split("|")[6]]
            if memes:
                c = lignes[memes[0]].split("|")
                if c[6].rstrip("/") == "https://safeonweb.be/en/news":
                    c[6] = x["u"]
                    lignes[memes[0]] = "|".join(c)
                continue
            lignes.append(ligne(x, source, (en, nl)))
            ajouts += 1
    lignes.sort(key=lambda l: l[:10], reverse=True)
    return lignes, ajouts


def main():
    lus = []
    for source, url, base, strict in FLUX:
        langues = []
        for langue in ("fr", "en", "nl"):
            try:
                langues.append(lire(url.format(langue)))
            except (OSError, ValueError, ET.ParseError) as e:
                print(f"::warning::{e}")
                langues.append([])
        if langues[0]:
            lus.append((source, base, strict, langues))
        elif source == "Safeonweb":  # source principale : l'heure affichée ne doit pas annoncer une vérification qui n'a pas eu lieu
            sys.exit("Flux Safeonweb illisible : fichier précédent conservé")
    lignes, ajouts = fusionner(open(FICHIER, encoding="utf-8").read(), lus)
    maj = datetime.now(ZoneInfo("Europe/Brussels")).strftime("%d/%m/%Y à %H:%M")
    with open(FICHIER, "w", encoding="utf-8") as f:
        f.write(f"#maj {maj}\n" + "\n".join(lignes) + "\n")
    print(f"{ajouts} campagne(s) ajoutée(s), {len(lignes)} au total ; {" ; ".join(f"{s} {len(l[0])} articles" for s, _, _, l in lus)}")


if __name__ == "__main__":
    main()
