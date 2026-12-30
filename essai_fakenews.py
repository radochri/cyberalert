import json, urllib.request
UA = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
B = "https://jasperbernaers.com/belgium-breach-tracker/"
for f in ("incidents.json", "feed.xml"):
    try:
        r = urllib.request.urlopen(urllib.request.Request(B + f, headers={"User-Agent": UA}), timeout=40); x = r.read().decode()
        print("==", f, r.status, len(x))
        if f.endswith("json"):
            d = json.loads(x); print(type(d).__name__, {k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in d.items()} if isinstance(d, dict) else len(d))
            L = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))
            print(json.dumps(L[0], ensure_ascii=False, indent=1))
            import collections
            for k in L[0]:
                c = collections.Counter(str(i.get(k))[:40] for i in L)
                if len(c) < 15: print(k, dict(c))
            for i in sorted(L, key=lambda i: str(i.get("date")), reverse=True)[:30]: print(json.dumps({k: str(v)[:90] for k, v in i.items() if k not in ("nl",)}, ensure_ascii=False)[:600])
        else: print(x[:1500])
    except Exception as e: print("== ÉCHEC", f, type(e).__name__, e)
