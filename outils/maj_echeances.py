"""Fins de support, un an avant et un an après aujourd'hui : python3 outils/maj_echeances.py DOSSIER  ->  echeances.json

DOSSIER : copie du dépôt public https://github.com/endoflife-date/endoflife.date
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

JOURS = 365
# fichier, nom affiché, famille, option : "lts" = versions à support long uniquement, sinon filtre sur la version
PRODUITS = [
    ("windows", "Windows", "Postes", ""), ("office", "Office", "Postes", ""), ("surface", "Surface", "Postes", ""),
    ("macos", "macOS", "Postes", ""), ("android", "Android", "Mobiles", ""), ("ios", "iOS", "Mobiles", ""),
    ("ipados", "iPadOS", "Mobiles", ""),
    ("windows-server", "Windows Server", "Serveurs", ""), ("msexchange", "Exchange Server", "Serveurs", ""),
    ("sharepoint", "SharePoint Server", "Serveurs", ""), ("debian", "Debian", "Serveurs", ""),
    ("ubuntu", "Ubuntu", "Serveurs", "lts"), ("rhel", "Red Hat Enterprise Linux", "Serveurs", ""),
    ("oracle-linux", "Oracle Linux", "Serveurs", ""),
    ("vmware-esxi", "VMware ESXi", "Virtualisation", ""), ("vmware-vcenter", "VMware vCenter", "Virtualisation", ""),
    ("proxmox-ve", "Proxmox VE", "Virtualisation", ""), ("citrix-vad", "Citrix Virtual Apps", "Virtualisation", ""),
    ("veeam-backup-and-replication", "Veeam Backup & Replication", "Sauvegarde", ""),
    ("veeam-backup-for-microsoft-365", "Veeam (Microsoft 365)", "Sauvegarde", ""),
    ("fortios", "FortiOS", "Réseau", ""), ("pan-os", "Palo Alto PAN-OS", "Réseau", ""),
    ("cisco-ios-xe", "Cisco IOS XE", "Réseau", ""), ("openssl", "OpenSSL", "Réseau", ""),
    ("zabbix", "Zabbix", "Réseau", ""),
    ("mssqlserver", "SQL Server", "Bases de données", r"^[\d.]+(-sp\d)?$"),
    ("oracle-database", "Oracle Database", "Bases de données", ""),
    ("postgresql", "PostgreSQL", "Bases de données", ""), ("mysql", "MySQL", "Bases de données", "lts"),
    ("mariadb", "MariaDB", "Bases de données", "lts"), ("mongodb", "MongoDB", "Bases de données", r"\.0$"),
    ("dotnet", ".NET", "Développement", ""), ("dotnetfx", ".NET Framework", "Développement", ""),
    ("powershell", "PowerShell", "Développement", ""), ("oracle-jdk", "Oracle JDK", "Développement", "lts"),
    ("microsoft-build-of-openjdk", "Microsoft OpenJDK", "Développement", ""), ("php", "PHP", "Développement", ""),
    ("python", "Python", "Développement", ""), ("nodejs", "Node.js", "Développement", "lts"),
    ("tomcat", "Apache Tomcat", "Développement", ""),
]
MICROSOFT = {"windows", "windows-server", "office", "mssqlserver", "msexchange", "sharepoint"}
LTSC = {"1607": "LTSB 2016", "1809": "LTSC 2019", "21H2": "LTSC 2021", "24H2": "LTSC 2024"}


def entete(texte):
    return yaml.safe_load(re.match(r"\s*---\n(.*?)\n---", texte, re.S).group(1))


def version(fichier, r):
    cycle, brut = str(r["releaseCycle"]), str(r.get("releaseLabel") or "")
    if fichier == "windows":
        num = " ".join(cycle.split("-")[:2]).upper()
        if "-iot" in cycle:
            return num + " IoT Enterprise" + (" LTSC" if "lts" in cycle else "")
        if cycle.endswith("-lts"):
            return num.split()[0] + " Entreprise " + LTSC.get(num.split()[1], "LTSC " + num.split()[1])
        if cycle.endswith("-w"):
            return num + " Famille et Pro"
        return num + " Entreprise et Éducation"
    if fichier == "windows-server":
        return cycle.upper().replace("-AC", " (canal annuel)")
    if fichier == "surface":
        return brut.replace("Surface ", "")
    brut = re.sub(r"\s*['(]*__CODENAME__['),]*", "", brut).strip()
    return brut if brut and "__" not in brut else cycle


def garder(option, r):
    if option == "lts":
        lts = r.get("lts")
        return lts is True or isinstance(lts, dt.date)
    return not option or bool(re.search(option, str(r["releaseCycle"])))


def lignes(dossier, auj):
    for fichier, nom, famille, option in PRODUITS:
        groupes = {}
        for r in entete((dossier / "products" / f"{fichier}.md").read_text(encoding="utf-8"))["releases"]:
            fin, suite = r.get("eol"), r.get("eoes")
            if not isinstance(fin, dt.date) or abs((fin - auj).days) > JOURS or not garder(option, r):
                continue
            suite = suite if isinstance(suite, dt.date) and suite > fin else None
            v = version(fichier, r)
            groupes.setdefault((fin, suite, v if fichier == "windows" else ""), []).append(v)
        for (fin, suite, _), vs in groupes.items():
            vs = list(dict.fromkeys(reversed(vs)))
            texte = vs[0] if len(vs) == 1 else ", ".join(vs[:-1]) + " et " + vs[-1]
            ligne = {"p": f"{nom} {texte}", "f": famille, "d": fin.isoformat(), "s": fichier}
            if suite:
                ligne["x"] = suite.isoformat()
            if fichier in MICROSOFT:
                ligne["m"] = 1
            yield ligne


def main():
    maintenant = dt.datetime.now(ZoneInfo("Europe/Brussels"))
    rows = sorted(lignes(Path(sys.argv[1]), maintenant.date()), key=lambda r: (r["d"], r["p"]))
    if len(rows) < 20:
        sys.exit("Trop peu d'échéances : fichier précédent conservé")
    donnees = {"maj": maintenant.strftime("%d/%m/%Y à %H:%M"), "maj_ms": int(maintenant.timestamp() * 1000),
               "produits": len(PRODUITS), "lignes": rows}
    Path("echeances.json").write_text(json.dumps(donnees, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"{len(rows)} échéances")


if __name__ == "__main__":
    main()
