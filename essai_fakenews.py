import re, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime as D
UA = "Mozilla/5.0 (compatible; CyberAlert/1.0; +https://github.com/radochri/cyberalert)"
R = "https://rss.rtbf.be/article/rss/"
QUI = r"\bbanques?\b|\bbank|beobank|nagelmackers|degroof|argenta|belfius|\bkbc\b|\bcbc\b|\bing\b|fortis|crelan|keytrade|delen|van breda|itsme|bancontact|payconiq|wero|bpost|proximus|telenet|\bvoo\b|orange belgium|\bsncb\b|\bnmbs\b|mutualit|csam|tax-?on-?web|myminfin|e-?box|hôpita|ziekenhui|commune|gemeente|\bville de\b|\bspf\b|\bfod\b|paiement|betaling|payment"
QUOI = r"suspen|pauz|pause|hors ligne|hors service|offline|panne|storing|outage|perturb|interr|indisponib|inaccessib|onbereikbaar|coupe|coupé|cyberincident|cyber ?incident|cyberattaque|cyberaanval|cyber ?attack|cybermenace|cyberdreiging"
for n, u in [("ITdaily FR", "https://itdaily.fr/feed/"), ("ITdaily NL", "https://itdaily.be/feed/"), ("ITdaily EN", "https://itdaily.com/feed/"),
             ("RTBF info", R + "highlight_rtbf_info.xml?source=internal"), ("RTBF économie", R + "highlight_rtbf_info-economie.xml?source=internal"),
             ("RTBF Belgique", R + "highlight_rtbf_info-belgique.xml?source=internal"), ("RTBF dernière minute", R + "rtbfinfo_homepage.xml"),
             ("L'Echo", "https://www.lecho.be/rss/politique_belgique.xml")]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=40)
        L = sorted(((D(i.findtext("pubDate")), i.findtext("title").strip()) for i in ET.fromstring(r.read()).iter("item")), reverse=True)
        K = [x for x in L if re.search(QUI, x[1], re.I) and re.search(QUOI, x[1], re.I)]
        print(f"== {n} : HTTP {r.status}, {len(L)} articles, de {L[-1][0]:%d/%m %H:%M} à {L[0][0]:%d/%m %H:%M}, retenus {len(K)}")
        for d, t in K: print(f"   {d:%d/%m %H:%M} | {t}")
    except Exception as e:
        print(f"== {n} : ÉCHEC {type(e).__name__} {e}")
