import subprocess, sys, time
subprocess.run('python3 -c "import yaml" || sudo apt-get install -y python3-yaml', shell=True, capture_output=True)
t = time.time(); r = subprocess.run(["python3", "outils/maj_bonjour.py"], capture_output=True, text=True); print("##", r.returncode, r.stdout[-1500:], r.stderr[-900:], round(time.time() - t), "s")
sh = lambda c: print("$", c, "\n" + subprocess.run(c, shell=True, capture_output=True, text=True).stdout[:2500])
sh("curl -s -m 30 https://bonjourlafuite.eu.org/ | grep -o '<a id=\"[^\"]*\" href=\"[^\"]*\"' | head -25")
print("=====\n" + open("bonjour.txt", encoding="utf-8").read())
# v2
