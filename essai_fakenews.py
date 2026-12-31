import re, html, urllib.request, urllib.robotparser, xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
UA = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
S = {
 "Surligneurs": "https://lessurligneurs.eu/feed/",
 "franceinfo vrai-ou-fake": "https://www.francetvinfo.fr/vrai-ou-fake.rss",
 "VRT NWS (tout)": "https://www.vrt.be/vrtnws/nl.rss.articles.xml",
 "Factcheck.Vlaanderen": "https://factcheck.vlaanderen/feed",
 "Knack factcheck": "https://www.knack.be/nieuws/factcheck/feed/",
 "EUvsDisinfo": "https://euvsdisinfo.eu/feed/",
 "Science Feedback": "https://science.feedback.org/feed/",
}
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30)
    return r.status, r.read()
now = datetime.now(timezone.utc)
for n, u in S.items():
    o = "{0.scheme}://{0.netloc}".format(urlsplit(u)); ok = "?"
    try:
        rob = get(o + "/robots.txt")[1].decode("utf-8", "replace")
        rp = urllib.robotparser.RobotFileParser(); rp.parse(rob.splitlines()); ok = rp.can_fetch(UA, u)
        notes = [l.strip()[:200] for l in rob.splitlines() if re.search(r"rss|feed|text and data|tdm|reserv|licen|robot.*interdit|prohibit", l, re.I)][:8]
    except Exception as e: notes = [f"robots illisible {e}"]
    if ok is False: print(f"== {n} : robots.txt interdit, non lu", notes); continue
    try:
        st, x = get(u); I = list(ET.fromstring(x).iter("item")); D = []
        for i in I:
            try: D.append((parsedate_to_datetime(i.findtext("pubDate")).astimezone(timezone.utc), html.unescape(i.findtext("title") or "").strip(), (i.findtext("link") or "").strip(), [c.text for c in i.findall("category")][:4]))
            except Exception: pass
        D.sort(reverse=True); J = lambda j: sum((now - d[0]).days < j for d in D)
        ch = ET.fromstring(x).find("channel"); print(f"== {n} : HTTP {st}, robots {ok}, {len(D)} articles, 7 j {J(7)}, 30 j {J(30)}, plus ancien {D[-1][0]:%d/%m/%Y}" if D else f"== {n} : vide", "| copyright:", ch.findtext("copyright"), "|", notes)
        for d in ([d for d in D if re.search(r"check", str(d[1:]), re.I)] if "tout" in n else D)[:10]: print("  ", f"{d[0]:%d/%m}", d[1][:130], "|", d[2][:120], d[3])
    except Exception as e: print(f"== {n} : ÉCHEC {type(e).__name__} {e}", ok, notes)
