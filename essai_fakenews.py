import subprocess
sh = lambda c: print("$", c[:80], "\n" + subprocess.run(c, shell=True, capture_output=True, text=True).stdout)
r = subprocess.run(["python3", "outils/maj_eno.py", "--etiquettes"], capture_output=True, text=True); print(r.returncode, r.stdout, r.stderr[-500:])
sh("curl -s -m 20 https://fmcybersecurity.com/data/attacks/README.md | head -c 5000")
sh("curl -s -m 20 'https://fmcybersecurity.com/en/insights/attacks/luxembourg/' | grep -o 'id=\"2026[^\"]*\"\\|href=\"[^\"]*2026-1[^\"]*\"' | head -8")
for c in ("UK", "GB", "LU", "NL", "DE"): sh(f"curl -s -o /dev/null -w '{c} %{{http_code}}' -m 20 https://www.ransomware.live/map/{c}")
for p in ("lu", "nl", "de", "uk"): print("#####" + p + "\n" + open(f"eno_{p}.txt", encoding="utf-8").read())
