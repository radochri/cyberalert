import re, urllib.request, xml.etree.ElementTree as ET
UA = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
A = "{http://www.w3.org/2005/Atom}"
for u in ("https://www.vrt.be/vrtnws/nl.rss.articles.xml", "https://www.vrt.be/vrtnws/fr.rss.articles.xml"):
    try:
        x = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30).read()
        E = ET.fromstring(x).findall(A + "entry"); L = []
        for e in E: L.append((e.findtext(A + "published") or "", e.findtext(A + "title"), next((l.get("href") for l in e.findall(A + "link") if "vrt.be" in l.get("href", "") and l.get("type", "text/html") == "text/html"), ""), "".join(c.text or "" for c in e if "tag" in c.tag.lower())))
        L.sort(reverse=True); K = [l for l in L if re.search(r"check|desinfo|désinfo|nepnieuws|nepbeeld|deepfake", " ".join(map(str, l)), re.I)]
        print("==", u, len(L), "articles, de", L[-1][0], "à", L[0][0], ";", len(K), "retenus ; balises", sorted({c.tag.split('}')[-1] for e in E for c in e}))
        for l in K[:15]: print("  ", *[str(z)[:130] for z in l], sep=" | ")
    except Exception as e: print("== ÉCHEC", u, type(e).__name__, e)
