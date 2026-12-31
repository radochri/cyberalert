import subprocess, sys
for _ in range(2):
    r = subprocess.run([sys.executable, "outils/maj_fakenews.py"], capture_output=True, text=True); print("##", r.returncode, r.stdout, r.stderr[-800:])
print(open("fakenews.txt", encoding="utf-8").read())
