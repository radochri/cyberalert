import json, urllib.request
r = urllib.request.Request("https://jasperbernaers.com/belgium-breach-tracker/incidents.json", headers={"User-Agent": "CyberAlert.be (+https://github.com/radochri/cyberalert)"})
d = json.load(urllib.request.urlopen(r, timeout=30))
for i in d["incidents"]: i.pop("summary", 0); i.pop("updates", 0); i.pop("sources", 0)
print(json.dumps(d, ensure_ascii=False))
