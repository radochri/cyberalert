import subprocess, csv, io, collections, datetime
UA = "CyberAlert.be (+https://github.com/radochri/cyberalert)"
g = lambda u: subprocess.run(["curl", "-sfL", "-m", "40", "-A", UA, u], capture_output=True).stdout.decode("utf-8", "replace")
print("ROBOTS", g("https://fmcybersecurity.com/robots.txt")[:900])
for c in ("nl", "de", "gb", "uk", "be"):
    t = g(f"https://fmcybersecurity.com/data/attacks/c-{c}-en.csv")
    if not t: print("==", c, "VIDE"); continue
    L = t.splitlines(); k = next((i for i, l in enumerate(L) if l.lower().count(",") > 3 or l.count(";") > 3), 0)
    print("==", c, len(t), "entête:", L[:k + 1]); d = ";" if L[k].count(";") > L[k].count(",") else ","
    R = list(csv.DictReader(io.StringIO("\n".join(L[k:])), delimiter=d)); print(len(R), list(R[0]))
    dk = next(x for x in R[0] if "date" in x.lower()); S = sorted(R, key=lambda r: r[dk], reverse=True)
    print(collections.Counter(r[dk][:7] for r in R).most_common(14))
    for x in R[0]:
        v = collections.Counter(r[x] for r in R)
        if len(v) < 25: print("  ", x, v.most_common(12))
    for r in S[:10 if c != "be" else 4]: print("  *", {a: (b or "")[:170] for a, b in r.items()})
