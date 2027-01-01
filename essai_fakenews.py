import subprocess, sys, re, urllib.request
sys.path.insert(0, "outils")
import maj_fuites as m
g = lambda u: subprocess.run(["curl", "-sfL", "-m", "60", "-A", m.AGENT, u], capture_output=True).stdout
print("ROBOTS", g("https://frenchbreaches.com/robots.txt").decode()[:1500])
x = g(m.FLUX); A = m.analyser(x); print("N", len(A), len(x), A[0]["d"], A[-1]["d"])
FR = r"\bfran[çc]ais|\bfrance\b|hexagon"
for a in A: print(a["d"].strftime("%Y-%m-%d %H:%M"), a["q"], m.belge(a) or "-", "T" if re.search(FR, a["tete"], re.I) else "c" if re.search(FR, a["corps"], re.I) else ".", len(re.findall(FR, a["corps"], re.I)), a["t"], m.secteur(a), m.personnes(a), m.types(a)[:70], sep="|")
