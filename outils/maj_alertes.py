"""Alertes CERT-FR en cours : python3 outils/maj_alertes.py  ->  alertes.json"""
import json
import re
import subprocess
import sys

BASE = "https://cert.cyber.gouv.fr/alerte/"


def get(url):
    done = subprocess.run(["curl", "-sfL", "--retry", "2", "-m", "30", url], capture_output=True)
    return done.stdout.decode("utf-8", "replace") if done.returncode == 0 else ""


def current(ref, bulletin):
    """Ligne à afficher, ou None si l'alerte est clôturée."""
    if bulletin.get("closed_at"):
        return None
    dates = [r["revision_date"][:10] for r in bulletin.get("revisions", []) if r.get("revision_date")]
    title = re.sub(r"^\s*\[m[àa]j\]\s*", "", bulletin["title"], flags=re.I).strip()
    return {"r": ref, "d": min(dates), "t": title}


def main():
    refs = sorted(set(re.findall(r"CERTFR-\d{4}-ALE-\d+", get(BASE + "feed/") or get(BASE))), reverse=True)[:25]
    if not refs:
        sys.exit("Alertes CERT-FR illisibles : fichier précédent conservé")
    rows = []
    for ref in refs:
        try:
            row = current(ref, json.loads(get(f"{BASE}{ref}/json/")))
        except (ValueError, KeyError):  # une seule fiche illisible : ne pas publier une liste tronquée
            sys.exit(f"Fiche {ref} illisible : fichier précédent conservé")
        if row:
            rows.append(row)
    rows.sort(key=lambda r: (r["d"], r["r"]), reverse=True)
    with open("alertes.json", "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
    print(f"{len(rows)} alertes en cours")


if __name__ == "__main__":
    main()
