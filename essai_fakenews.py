import subprocess, os
r = subprocess.run(["git", "clone", "-q", "--depth", "1", "https://framagit.org/aeris/bonjour-la-fuite.git", "/tmp/blf"], capture_output=True, text=True, timeout=300); print("clone", r.returncode, r.stderr[-300:])
sh = lambda c: print("$", c, "\n" + subprocess.run(c, shell=True, capture_output=True, text=True).stdout[:7000])
sh("cd /tmp/blf; git log -1 --format='%ci %s'; ls -la; git ls-files | sed 's#/[^/]*$##' | sort | uniq -c | sort -rn | head -20; git ls-files | grep -v -i 'png\\|svg\\|jpg\\|webp' | head -60")
sh("cd /tmp/blf; cat README* | head -60; head -25 LICENSE*")
sh("cd /tmp/blf; for f in $(git ls-files | grep -i 'ya\\?ml$\\|json$' | grep -v ci | head -3); do echo \"== $f\"; wc -c $f; head -c 1800 $f; done")
sh("curl -s -m 20 https://bonjourlafuite.eu.org/robots.txt | head -20; curl -sI -m 20 https://bonjourlafuite.eu.org/feed.xml | head -3; curl -s -m 30 https://bonjourlafuite.eu.org/ | grep -i 'rel=.\\?alternate\\|atom\\|rss' | head")
