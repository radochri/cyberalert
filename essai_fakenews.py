import subprocess
print(subprocess.run("curl -sL -m 40 -A 'CyberAlert.be (+https://github.com/radochri/cyberalert)' -w '\n#HTTP %{http_code}' https://fmcybersecurity.com/data/attacks/c-fr-en.csv", shell=True, capture_output=True, text=True).stdout)
