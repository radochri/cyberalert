import subprocess, sys
sys.path.insert(0, "outils"); import maj_fuites as m
r = subprocess.run([sys.executable, "outils/maj_fuites.py"], capture_output=True, text=True); print("##", r.returncode, r.stdout, r.stderr[-600:])
x = subprocess.run(["curl", "-sfL", "-m", "60", "-A", m.AGENT, m.FLUX], capture_output=True).stdout
print("EXCLUS"); [print("  ", a["t"], "|", m.belge(a), "|", a["tete"][:130]) for a in m.analyser(x) if not m.francais(a)]
print(open("fuites_fr.txt", encoding="utf-8").read())
