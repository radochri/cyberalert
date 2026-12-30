import urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime as D
UA = "Mozilla/5.0 (compatible; CyberAlert/1.0; +https://github.com/radochri/cyberalert)"
for n, u in [("Faky", "https://rss.rtbf.be/article/rss/highlight_rtbf_fact-checking.xml?source=internal"),
             ("EDMO FR fact-check", "https://belux.edmo.eu/fr/category/fact-check-fr/feed/"),
             ("EDMO FR tout", "https://belux.edmo.eu/fr/feed/"),
             ("EDMO EN", "https://belux.edmo.eu/feed/")]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=40)
        x = r.read(); it = list(ET.fromstring(x).iter("item"))
        L = sorted(((D(i.findtext("pubDate")), i.findtext("title").strip(), i.findtext("link").strip()) for i in it), reverse=True)
        print(f"== {n} : HTTP {r.status}, {len(x)} octets, {len(L)} articles, de {L[-1][0]:%d/%m/%Y} à {L[0][0]:%d/%m/%Y}")
        for d, t, l in L[:8]: print(f"{d:%d/%m/%Y} | {t} | {l}")
    except Exception as e:
        print(f"== {n} : ÉCHEC {type(e).__name__} {e}")
