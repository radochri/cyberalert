"""Tableau de bord CVE : python3 outils/maj_cve.py  ->  cve.json. Sources : NVD (miroir fkie-cad), CISA KEV, EPSS."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Affected:
    """Produit cité par une source structurée, avec son statut déclaré."""

    source: str  # « NVD » (configurations CPE) ou « CNA » (fiche CVE)
    kind: str  # « cpe » ou « name »
    vendor: str
    product: str
    part: str = ""  # a, o ou h ; vide pour kind == « name »
    status: str = "affected"  # affected, unaffected ou unknown
    versions: str = ""


@dataclass
class CveRecord:
    cve_id: str
    description: str | None = None
    published: str | None = None
    modified: str | None = None
    cvss_score: float | None = None
    cvss_version: str | None = None
    cvss_severity: str | None = None
    cvss_vector: str | None = None
    solutions: str | None = None
    cwes: list[str] = field(default_factory=list)
    references: list[dict] = field(default_factory=list)  # {"url", "tags"}
    affected: list[Affected] = field(default_factory=list)
    rejected: bool = False


from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
UTC = timezone.utc


def now_utc() -> datetime:
    return datetime.now(UTC)


def to_storage(value: str | datetime | None) -> str | None:
    """Normalise une date en UTC. Une date sans fuseau est réputée UTC (cas de la NVD).

    Le format de longueur fixe garantit que l'ordre alphabétique est l'ordre chronologique.
    """
    if not value:
        return None
    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        except ValueError:
            return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    value = value.astimezone(UTC)
    return value.strftime("%Y-%m-%dT%H:%M:%S.") + f"{value.microsecond // 1000:03d}Z"


def from_storage(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value.replace("Z", "+00:00")) if value else None


def format_paris(value: str | None, missing: str = "indisponible") -> str:
    parsed = from_storage(value)
    return parsed.astimezone(PARIS).strftime("%d/%m/%Y %H:%M") if parsed else missing


def paris_day_bounds(start: date, end: date) -> tuple[datetime, datetime]:
    """Du début du premier jour à la fin du dernier jour (heure de Paris), en UTC."""
    first = datetime.combine(start, time.min, PARIS)
    last = datetime.combine(end + timedelta(days=1), time.min, PARIS)
    return first.astimezone(UTC), last.astimezone(UTC) - timedelta(milliseconds=1)


import json
import re
from dataclasses import dataclass
from fnmatch import fnmatchcase

LEVEL_LABELS = {1: "Identifiant CPE", 2: "Éditeur + produit de la fiche CVE", 3: "Alias validé"}

LEGAL_FORMS = {"inc", "corp", "corporation", "gmbh", "ltd", "llc", "limited"}
# Noms d'éditeur relevés dans les fiches CVE -> éditeur correspondant dans les CPE.
VENDOR_ALIASES = {
    "apachesoftwarefoundation": "apache",
    "aristanetworks": "arista",
    "hewlettpackardenterprisehpe": "hpe",
    "hewlettpackardenterprise": "hpe",
    "jenkinsproject": "jenkins",
    "junipernetworks": "juniper",
    "phpgroup": "php",
    "pythonsoftwarefoundation": "python",
    "spring": "vmware",
    "zoomcommunications": "zoom",
}


def normalize(text: str) -> str:
    """Minuscules, « & » devient « and », seuls lettres et chiffres sont conservés."""
    return re.sub(r"[\W_]+", "", (text or "").replace("\\", "").lower().replace("&", "and"))


def vendor_key(vendor: str) -> str:
    words = [w for w in re.split(r"[\s,.]+", (vendor or "").lower()) if w and w not in LEGAL_FORMS]
    key = normalize("".join(words))
    return VENDOR_ALIASES.get(key, key)


def product_keys(vendor: str, product: str) -> set[str]:
    """« Apache Tomcat » et « tomcat » désignent le même produit de l'éditeur Apache."""
    key, prefix = normalize(product), vendor_key(vendor)
    keys = {key}
    if prefix and key.startswith(prefix) and len(key) > len(prefix):
        keys.add(key[len(prefix):])
    return keys - {""}


def split_cpe(criteria: str) -> list[str]:
    """Découpe un CPE 2.3 sur les « : » non échappés et retire les échappements."""
    return [part.replace("\\", "") for part in re.split(r"(?<!\\):", criteria)]


@dataclass(frozen=True)
class Match:
    level: int
    reason: str


class ProductMatcher:
    """Règles compilées d'un produit surveillé.

    cpes    : « part:éditeur:produit » ; « * » accepté dans les règles livrées et validées.
    aliases : « éditeur|produit » ; « * » accepté dans la partie produit.
    """

    def __init__(self, product_id: int, cpes: list[str], aliases: list[str]):
        self.product_id = product_id
        self.cpes = []
        self.names: set[tuple[str, str]] = set()
        for cpe in cpes:
            part, vendor, product = cpe.lower().split(":", 2)
            self.cpes.append((part, vendor_key(vendor), product, cpe))
            if not re.search(r"[*?\[]", product):
                self.names |= {(vendor_key(vendor), k) for k in product_keys(vendor, product)}
        self.aliases = []
        for alias in aliases:
            vendor, product = alias.lower().split("|", 1)
            self.aliases.append((vendor_key(vendor), product, alias))

    def match(self, kind: str, source: str, part: str, vendor: str, product: str) -> Match | None:
        vkey, lowered = vendor_key(vendor), " ".join(product.lower().split())
        if kind == "cpe":
            for want_part, want_vendor, want_product, label in self.cpes:
                if want_part in ("*", part) and want_vendor == vkey and (
                    fnmatchcase(lowered, want_product) or normalize(lowered) == normalize(want_product)
                ):
                    return Match(1, f"CPE déclaré affecté par {source} : {part}:{vendor}:{product} "
                                    f"(règle {label})")
            return None
        for key in product_keys(vendor, product):
            if (vkey, key) in self.names:
                return Match(2, f"Champs structurés de la fiche CVE : éditeur « {vendor} », "
                                f"produit « {product} »")
        for want_vendor, want_product, label in self.aliases:
            if want_vendor == vkey and fnmatchcase(lowered, want_product):
                return Match(3, f"Alias validé « {label} » : éditeur « {vendor} », produit « {product} »")
        return None


class MatcherSet:
    """Tous les produits surveillés, avec mémorisation des couples déjà évalués."""

    def __init__(self, rows):
        self.matchers = [ProductMatcher(r["id"], json.loads(r["cpes"]), json.loads(r["aliases"]))
                         for r in rows]
        self._cache: dict[tuple, list[tuple[int, Match]]] = {}

    def find(self, kind: str, source: str, part: str, vendor: str, product: str):
        key = (kind, source, part, vendor, product)
        if key not in self._cache:
            self._cache[key] = [(m.product_id, hit) for m in self.matchers
                                if (hit := m.match(*key))]
        return self._cache[key]


import re

CVE_ID = re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.IGNORECASE)
EMPTY = {"", "n/a", "na", "-", "unspecified"}
MAX_VERSIONS = 40


def join_versions(items) -> str:
    items = list(dict.fromkeys(i for i in items if i))
    extra = len(items) - MAX_VERSIONS
    return " ; ".join(items[:MAX_VERSIONS]) + (f" ; … (+{extra})" if extra > 0 else "")


def version_range(entry: dict) -> str:
    start = str(entry.get("version") or "").strip()
    start = "" if start.lower() in EMPTY | {"0", "*"} else start
    for key, sign in (("lessThan", "<"), ("lessThanOrEqual", "≤")):
        if entry.get(key):
            return f"{start + ' → ' if start else ''}{sign} {entry[key]}"
    return start


def entry_status(entry: dict) -> str:
    """Statut d'un produit cité. Un produit « unaffected » ne doit jamais remonter en alerte."""
    default = entry.get("defaultStatus")
    statuses = {v.get("status") for v in entry.get("versions") or []}
    if "affected" in statuses or default == "affected":
        return "affected"
    known = (statuses | {default}) - {None}
    return "unaffected" if known == {"unaffected"} else "unknown"


def parse_affected_entries(entries) -> list[Affected]:
    """Bloc « affected » d'une fiche CVE : noms éditeur/produit et CPE éventuels du CNA."""

    grouped: dict[tuple, dict[str, list[str]]] = {}
    for entry in entries or []:
        vendor = " ".join(str(entry.get("vendor") or "").split()) or "n/a"
        product = " ".join(str(entry.get("product") or entry.get("packageName") or "").split())
        status = entry_status(entry)
        versions = [version_range(v) for v in entry.get("versions") or [] if v.get("status") == status]
        if status == "affected" and not any(versions) and entry.get("defaultStatus") == "affected":
            versions = ["toutes, sauf exception déclarée par l'éditeur"]
        package = entry.get("packageName")
        if package and package != product:
            versions = [f"[{package}] {v}".strip() for v in versions or [""]]
        keys = set()
        if product.lower() not in EMPTY:
            keys.add(("name", "", vendor, product))
        for cpe in entry.get("cpes") or []:
            parts = split_cpe(cpe)
            if len(parts) >= 5 and parts[0] == "cpe" and parts[4].lower() not in {"*", "-"}:
                keys.add(("cpe", parts[2], parts[3], parts[4]))
        for key in keys:
            grouped.setdefault(key, {}).setdefault(status, []).extend(versions)
    result = []
    for (kind, part, vendor, product), statuses in grouped.items():
        # Un même produit peut être cité plusieurs fois (un paquet par ligne) : « affected » prime.
        status = next(s for s in ("affected", "unknown", "unaffected") if s in statuses)
        result.append(Affected("CNA", kind, vendor, product, part, status, join_versions(statuses[status])))
    return result


def clean_cwes(values) -> list[str]:
    return sorted({v for v in values if v and re.fullmatch(r"CWE-\d+", v)}, key=lambda c: int(c[4:]))


def parse_cve(cve: dict) -> CveRecord:
    descriptions = cve.get("descriptions") or []
    description = next((d["value"] for d in descriptions if d.get("lang") == "en"), None)
    record = CveRecord(
        cve_id=cve["id"].upper(), description=description,
        published=to_storage(cve.get("published")), modified=to_storage(cve.get("lastModified")),
        rejected=cve.get("vulnStatus") == "Rejected",
        cwes=clean_cwes(d.get("value") for w in cve.get("weaknesses") or []
                        for d in w.get("description") or []),
        references=[{"url": r["url"], "tags": r.get("tags") or []}
                    for r in cve.get("references") or [] if r.get("url")],
    )
    best_metric(record, cve.get("metrics") or {})
    if not record.rejected:
        record.affected = parse_configurations(cve.get("configurations")) + parse_affected_entries(
            entry for block in cve.get("affected") or [] for entry in block.get("affectedData") or [])
    return record


def best_metric(record: CveRecord, metrics: dict) -> None:
    """Score principal (« Primary ») d'abord, puis version CVSS la plus récente."""
    candidates = []
    for order, key in enumerate(("cvssMetricV40", "cvssMetricV31", "cvssMetricV30", "cvssMetricV2")):
        for metric in metrics.get(key) or []:
            if (metric.get("cvssData") or {}).get("baseScore") is not None:
                candidates.append((metric.get("type") != "Primary", order, metric))
    # Un score v2 ne passe jamais devant un score v3 ou v4.
    candidates.sort(key=lambda c: (c[1] == 3, c[0], c[1]))
    if candidates:
        metric = candidates[0][2]
        data = metric["cvssData"]
        record.cvss_score = float(data["baseScore"])
        record.cvss_version = data.get("version")
        record.cvss_severity = data.get("baseSeverity") or metric.get("baseSeverity")
        record.cvss_vector = data.get("vectorString")


def parse_configurations(configurations) -> list[Affected]:
    """Ne garde que les CPE marqués vulnérables : les plateformes d'exécution sont ignorées."""
    found: dict[tuple, list[str]] = {}
    for configuration in configurations or []:
        for node in configuration.get("nodes") or []:
            for match in node.get("cpeMatch") or []:
                if not match.get("vulnerable"):
                    continue
                parts = split_cpe(match["criteria"])
                found.setdefault(tuple(parts[2:5]), []).append(cpe_versions(match, parts))
    return [Affected("NVD", "cpe", vendor, product, part, "affected", join_versions(versions))
            for (part, vendor, product), versions in found.items()]


def cpe_versions(match: dict, parts: list[str]) -> str:
    bounds = [f"{sign} {match[key]}" for key, sign in (
        ("versionStartIncluding", "≥"), ("versionStartExcluding", ">"),
        ("versionEndIncluding", "≤"), ("versionEndExcluding", "<")) if match.get(key)]
    if bounds:
        return " et ".join(bounds)
    version, update = parts[5], parts[6]
    if version in ("*", "-"):
        return ""
    return version + (f" {update}" if update not in ("*", "-") else "")


NOT_SEEN = "Aucun identifiant CPE observé dans la NVD : seul le nom exact déclaré par l'éditeur est reconnu."

SEED_NAME = "Grande entreprise"


def p(name: str, cpes: str = "", *aliases: str, note: str = "") -> dict:
    return {"name": name, "cpes": cpes.split(), "aliases": list(aliases), "note": note}


SEED_PRODUCTS = [
    # Systèmes d'exploitation
    p("Microsoft Windows", "o:microsoft:windows_10* o:microsoft:windows_11*",
      "microsoft|windows 10 *", "microsoft|windows 11 *", note="Couvre Windows 10 et 11."),
    p("Microsoft Windows Server", "o:microsoft:windows_server_*", "microsoft|windows server *"),
    p("Apple macOS", "o:apple:macos o:apple:mac_os_x"),
    p("Apple iOS", "o:apple:iphone_os", "apple|ios", "apple|ios and ipados"),
    p("Apple iPadOS", "o:apple:ipados o:apple:ipad_os", "apple|ios and ipados"),
    p("Google Android", "o:google:android"),
    p("Canonical Ubuntu", "o:canonical:ubuntu_linux", "canonical|ubuntu", "canonical|ubuntu [0-9]*"),
    p("Debian GNU/Linux", "o:debian:debian_linux"),
    p("Red Hat Enterprise Linux", "o:redhat:enterprise_linux*",
      "red hat|red hat enterprise linux", "red hat|red hat enterprise linux [0-9]*"),
    p("SUSE Linux Enterprise Server", "o:suse:linux_enterprise_server",
      "suse|suse linux enterprise server [0-9]*"),
    # Navigateurs, applications et protection des postes
    p("Google Chrome", "a:google:chrome"),
    p("Microsoft Edge", "a:microsoft:edge a:microsoft:edge_chromium", "microsoft|microsoft edge*"),
    p("Mozilla Firefox", "a:mozilla:firefox a:mozilla:firefox_esr"),
    p("Microsoft Office", "a:microsoft:office a:microsoft:office_20* a:microsoft:365_apps "
      "a:microsoft:office_long_term_servicing_channel",
      "microsoft|microsoft 365 apps*", "microsoft|microsoft office 20*",
      "microsoft|microsoft office ltsc*", "microsoft|microsoft office 365*"),
    p("Adobe Acrobat Reader", "a:adobe:acrobat_reader a:adobe:acrobat_reader_dc",
      note="Adobe Acrobat (version payante) est un produit distinct, non couvert."),
    p("7-Zip", "a:7-zip:7-zip"),
    p("VLC media player", "a:videolan:vlc_media_player", "videolan|vlc"),
    p("Microsoft Defender for Endpoint",
      "a:microsoft:defender_for_endpoint* a:microsoft:windows_defender_for_endpoint",
      "microsoft|microsoft defender for endpoint*"),
    p("CrowdStrike Falcon Sensor", "a:crowdstrike:falcon", "crowdstrike|falcon sensor*"),
    p("SentinelOne Agent", "", "sentinelone|agent", "sentinelone|sentinelone agent", note=NOT_SEEN),
    # Messagerie, collaboration et plateformes de travail
    p("Microsoft Exchange Server",
      "a:microsoft:exchange_server a:microsoft:exchange_server_subscription_edition",
      "microsoft|microsoft exchange server*"),
    p("Microsoft SharePoint Server",
      "a:microsoft:sharepoint_server a:microsoft:sharepoint_enterprise_server",
      "microsoft|microsoft sharepoint server*", "microsoft|microsoft sharepoint enterprise server*"),
    p("Microsoft Teams", "a:microsoft:teams", "microsoft|microsoft teams for *"),
    p("Zoom Workplace", "a:zoom:workplace a:zoom:workplace_desktop "
      "a:zoom:workplace_virtual_desktop_infrastructure a:zoom:zoom", "zoom|zoom workplace*"),
    p("Cisco Webex Meetings", "a:cisco:webex_meetings"),
    p("Atlassian Confluence Data Center", "a:atlassian:confluence_data_center"),
    p("Atlassian Jira Software Data Center",
      "a:atlassian:jira_software_data_center a:atlassian:jira_data_center"),
    p("Atlassian Bitbucket Data Center", "a:atlassian:bitbucket_data_center"),
    p("GitLab", "a:gitlab:gitlab"),
    p("GitHub Enterprise Server", "a:github:enterprise_server"),
    # Réseau et contrôle des accès réseau
    p("Cisco IOS", "o:cisco:ios", "cisco|cisco ios software"),
    p("Cisco IOS XE", "o:cisco:ios_xe", "cisco|cisco ios xe software"),
    p("Cisco NX-OS", "o:cisco:nx-os", "cisco|cisco nx-os software"),
    p("Juniper Junos OS", "o:juniper:junos", "juniper|junos os",
      note="Junos OS Evolved est un produit distinct, non couvert."),
    p("HPE ArubaOS", "o:arubanetworks:arubaos o:hp:arubaos", "hpe|arubaos (aos)*",
      "hpe|hpe aruba networking wireless operating system*"),
    p("HPE Aruba AOS-CX", "o:hpe:arubaos-cx o:arubanetworks:aos-cx", "hpe|aos-cx",
      "hpe|hpe aruba networking aos-cx"),
    p("Arista EOS", "o:arista:eos"),
    p("Cisco Identity Services Engine", "a:cisco:identity_services_engine",
      "cisco|cisco identity services engine software"),
    p("HPE Aruba ClearPass Policy Manager",
      "a:arubanetworks:clearpass_policy_manager a:hp:aruba_clearpass_policy_manager",
      "hpe|clearpass policy manager (cppm)", "hpe|hpe aruba networking clearpass policy manager*"),
    p("Fortinet FortiManager", "*:fortinet:fortimanager"),
    # Pare-feu, VPN et passerelles applicatives
    p("Fortinet FortiOS", "o:fortinet:fortios"),
    p("Palo Alto Networks PAN-OS", "o:paloaltonetworks:pan-os"),
    p("Check Point Quantum Security Gateway",
      "o:checkpoint:quantum_security_gateway_firmware a:checkpoint:security_gateway",
      "checkpoint|quantum security gateway*"),
    p("Cisco Adaptive Security Appliance Software", "*:cisco:adaptive_security_appliance_software",
      "cisco|cisco secure firewall adaptive security appliance (asa)*",
      "cisco|cisco adaptive security appliance (asa) software"),
    p("Cisco Secure Firewall Threat Defense",
      "*:cisco:secure_firewall_threat_defense *:cisco:firepower_threat_defense",
      "cisco|cisco secure firewall threat defense (ftd) software",
      "cisco|cisco firepower threat defense software"),
    p("Ivanti Connect Secure", "a:ivanti:connect_secure"),
    p("NetScaler ADC", "*:citrix:netscaler_application_delivery_controller* "
      "*:citrix:application_delivery_controller*", "citrix|netscaler adc*", "netscaler|adc*"),
    p("F5 BIG-IP", "a:f5:big-ip_[!n]*", "f5|big-ip", note="BIG-IP Next est un produit distinct, non couvert."),
    p("SonicWall SonicOS", "o:sonicwall:sonicos"),
    p("Sophos Firewall", "*:sophos:firewall o:sophos:firewall_firmware o:sophos:sfos "
      "o:sophos:xg_firewall_firmware"),
    # Virtualisation, bureaux distants et sauvegardes
    p("VMware ESXi", "o:vmware:esxi"),
    p("VMware vCenter Server", "a:vmware:vcenter_server", "vmware|vmware vcenter", "vmware|vcenter"),
    p("Microsoft Hyper-V", note="Microsoft publie les failles Hyper-V sous Windows et Windows Server, "
      "sans identifiant propre : cette ligne ne peut rien faire remonter. Surveiller ces deux produits."),
    p("Omnissa Horizon 8", "a:vmware:horizon", "omnissa|horizon 8", "omnissa|omnissa horizon 8",
      note="CPE observé uniquement sous l'ancien éditeur VMware."),
    p("Citrix Virtual Apps and Desktops", "a:citrix:virtual_apps_and_desktops"),
    p("Nutanix AHV", "", "nutanix|ahv", "nutanix|nutanix ahv", note=NOT_SEEN),
    p("Veeam Backup & Replication", "a:veeam:veeam_backup_&_replication"),
    p("Commvault Software", "a:commvault:commvault a:commvault:commcell", "commvault|commvault cloud"),
    p("NetBackup", "a:veritas:netbackup", "cohesity|netbackup*", "veritas|netbackup*"),
    p("Acronis Cyber Protect", "a:acronis:cyber_protect", "acronis|acronis cyber protect [0-9]*"),
    # Identités, privilèges et gestion du parc
    p("Microsoft Entra Connect Sync",
      "a:microsoft:entra_connect a:microsoft:azure_active_directory_connect"),
    p("Microsoft Active Directory Federation Services",
      "a:microsoft:active_directory_federation_services",
      note="La plupart des failles AD FS sont publiées sous Windows Server."),
    p("Microsoft Active Directory Certificate Services",
      note="Microsoft publie les failles AD CS sous Windows Server, sans identifiant propre : cette "
      "ligne ne peut rien faire remonter. Surveiller Windows Server."),
    p("Keycloak", "a:redhat:keycloak a:redhat:build_of_keycloak", "keycloak|keycloak",
      "red hat|red hat build of keycloak*"),
    p("Ping Identity PingFederate", "a:pingidentity:pingfederate"),
    p("CyberArk Privileged Access Manager", "a:cyberark:privileged_access_manager "
      "a:cyberark:password_vault a:cyberark:enterprise_password_vault"),
    p("Microsoft Configuration Manager", "a:microsoft:configuration_manager_* "
      "a:microsoft:endpoint_configuration_manager a:microsoft:system_center_configuration_manager",
      "microsoft|microsoft configuration manager*"),
    p("Omnissa Workspace ONE UEM", "a:vmware:workspace_one_uem a:vmware:workspace_one_uem_console",
      "omnissa|workspace one uem", "omnissa|omnissa workspace one uem",
      note="CPE observé uniquement sous l'ancien éditeur VMware."),
    p("ManageEngine Endpoint Central",
      "a:zohocorp:manageengine_endpoint_central a:zohocorp:manageengine_desktop_central"),
    p("Jamf Pro", "a:jamf:jamf", "jamf|jamf pro"),
    # Serveurs web, serveurs applicatifs et messagerie technique
    p("Apache HTTP Server", "a:apache:http_server"),
    p("NGINX", "a:f5:nginx a:f5:nginx_plus a:f5:nginx_open_source a:nginx:nginx"),
    p("Microsoft Internet Information Services", "a:microsoft:internet_information_services "
      "a:microsoft:internet_information_server",
      note="Les failles récentes d'IIS sont généralement publiées sous Windows Server."),
    p("Apache Tomcat", "a:apache:tomcat"),
    p("Oracle WebLogic Server", "a:oracle:weblogic_server"),
    p("IBM WebSphere Application Server", "a:ibm:websphere_application_server",
      "ibm|websphere application server*"),
    p("Red Hat JBoss Enterprise Application Platform",
      "a:redhat:jboss_enterprise_application_platform",
      "red hat|red hat jboss enterprise application platform*"),
    p("HAProxy", "a:haproxy:haproxy"),
    p("Apache ActiveMQ", "a:apache:activemq a:apache:activemq_broker a:apache:activemq_all "
      "a:apache:activemq_web", "apache|apache activemq client",
      note="ActiveMQ Artemis est un produit distinct, non couvert."),
    p("RabbitMQ", "a:broadcom:rabbitmq_server a:vmware:rabbitmq a:pivotal_software:rabbitmq",
      "rabbitmq|rabbitmq-server"),
    # Bases de données et plateformes de données
    p("Microsoft SQL Server", "a:microsoft:sql_server a:microsoft:sql_server_20[0-9][0-9]",
      "microsoft|microsoft sql server 20*"),
    p("Oracle Database", "a:oracle:database_server a:oracle:database"),
    p("MySQL", "a:oracle:mysql a:oracle:mysql_server"),
    p("PostgreSQL", "a:postgresql:postgresql", "n/a|postgresql"),
    p("MariaDB Server", "a:mariadb:mariadb", "mariadb|mariadb server"),
    p("MongoDB Server", "a:mongodb:mongodb", "mongodb|mongodb server"),
    p("Redis", "a:redis:redis a:redislabs:redis"),
    p("Elasticsearch", "a:elastic:elasticsearch"),
    p("Apache Kafka", "a:apache:kafka"),
    p("Apache Cassandra", "a:apache:cassandra"),
    # Langages, environnements d'exécution et frameworks
    p("OpenJDK", "a:oracle:openjdk a:redhat:build_of_openjdk", "red hat|red hat build of openjdk*",
      note="Les failles Java sont souvent déclarées sous Oracle JDK/Java SE, produit distinct non couvert."),
    p("Microsoft .NET", "a:microsoft:.net", "microsoft|.net [0-9]*",
      note=".NET Framework est un produit distinct, non couvert."),
    p("Python CPython", "a:python:python", "python|cpython"),
    p("Node.js", "a:nodejs:node.js", "nodejs|node"),
    p("PHP", "a:php:php"),
    p("Go", "a:golang:go", "go standard library|*", "go toolchain|*"),
    p("Spring Framework", "a:vmware:spring_framework a:pivotal_software:spring_framework"),
    p("Django", "a:djangoproject:django"),
    p("Laravel", "a:laravel:laravel a:laravel:framework"),
    p("Microsoft ASP.NET Core", "a:microsoft:asp.net_core", "microsoft|asp.net core [0-9]*"),
    # Conteneurs, déploiement et automatisation
    p("Docker Engine", "a:docker:engine a:docker:docker a:mobyproject:moby", "moby|moby",
      "moby|docker engine"),
    p("Docker Desktop", "a:docker:docker_desktop a:docker:desktop"),
    p("Kubernetes", "a:kubernetes:kubernetes a:kubernetes:kube-apiserver"),
    p("Red Hat OpenShift Container Platform", "a:redhat:openshift_container_platform*",
      "red hat|red hat openshift container platform [0-9]*"),
    p("SUSE Rancher", "a:suse:rancher a:rancher:rancher"),
    p("Helm", "a:helm:helm"),
    p("Jenkins", "a:jenkins:jenkins", note="Le serveur Jenkins seulement, pas ses extensions."),
    p("Red Hat Ansible Automation Platform", "a:redhat:ansible_automation_platform",
      "red hat|red hat ansible automation platform*"),
    p("HashiCorp Terraform", "a:hashicorp:terraform a:hashicorp:terraform_enterprise"),
    p("HashiCorp Vault", "a:hashicorp:vault", "hashicorp|vault enterprise"),
    # Supervision, sécurité et composants système
    p("Splunk Enterprise", "a:splunk:splunk", "splunk|splunk enterprise"),
    p("IBM QRadar SIEM", "a:ibm:qradar_security_information_and_event_manager", "ibm|qradar",
      "ibm|qradar siem", "ibm|qradar security information and event manage*"),
    p("Grafana", "a:grafana:grafana", "grafana|grafana oss", "grafana|grafana enterprise",
      "grafana|grafana/grafana", "grafana|grafana/grafana-enterprise"),
    p("Kibana", "a:elastic:kibana"),
    p("Prometheus", "a:prometheus:prometheus"),
    p("Zabbix", "a:zabbix:zabbix a:zabbix:zabbix_server a:zabbix:zabbix-agent a:zabbix:zabbix-agent2"),
    p("Paessler PRTG Network Monitor", "a:paessler:prtg_network_monitor"),
    p("OpenSSH", "a:openbsd:openssh"),
    p("OpenSSL", "a:openssl:openssl"),
    p("Sudo", "a:sudo_project:sudo a:todd_miller:sudo"),
]


# --- Calcul du tableau de bord --------------------------------------------------------------------
import collections, csv, gzip, io, json, lzma, os, subprocess, sys, tempfile

GH = "https://github.com/fkie-cad/nvd-json-data-feeds/releases/latest/download/CVE-%s.json.xz"
ONE = "https://raw.githubusercontent.com/fkie-cad/nvd-json-data-feeds/main/CVE-%s/CVE-%s-%sxx/%s.json"
KEV_URL = "https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.csv"
EPSS_URL = "https://raw.githubusercontent.com/empiricalsec/epss_scores/main/%d/epss_scores-%s.csv.gz"


def get(url, needed=True):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "f")
        done = subprocess.run(["curl", "-sfL", "--retry", "3", "-m", "240", "-o", path, url])
        if done.returncode == 0:
            return open(path, "rb").read()
    if needed:
        sys.exit("ECHEC : source illisible, ne rien publier : " + url)
    return None


KINDS = [  # libellé français, d'après la description puis le type de faiblesse (CWE)
    ("Exécution de code", r"remote code execution|execut\w* (of )?(arbitrary|remote|malicious) (code|commands?)|arbitrary code|execute code|arbitrary (os )?command|code injection|\brce\b", {94, 95, 502, 1336}),
    ("Injection de commandes", r"command injection", {77, 78, 88}),
    ("Injection SQL", r"sql injection", {89}),
    ("Contournement d'accès", r"authentication bypass|bypass(es|ing)? authentication|missing authentication|improper authentication|authentication vulnerability", {287, 288, 306, 294, 303, 1390}),
    ("Élévation de privilèges", r"elevat\w+ (of )?(their )?privilege|escalat\w+ (of )?(their )?privilege|privilege (escalation|elevation)|gain(ing)? (root|admin\w*)", {250, 269, 266}),
    ("Traversée de répertoire", r"path traversal|directory traversal", {22, 23, 36}),
    ("Requête forgée côté serveur", r"server-side request forgery|\bssrf\b", {918}),
    ("Script intersites (XSS)", r"cross-site scripting|\bxss\b", {79}),
    ("Contrôle d'accès défaillant", r"improper access control|(incorrect|missing|improper) authorization|unrestricted (file )?upload", {284, 285, 639, 862, 863, 434}),
    ("Corruption de mémoire", r"use.after.free|out.of.bounds|buffer overflow|heap corruption|memory corruption|type confusion", {119, 120, 121, 122, 125, 190, 415, 416, 787, 843}),
    ("Fuite d'informations", r"information disclosure|disclos\w+|sensitive information", {200, 201, 532}),
    ("Déni de service", r"denial.of.service|crash", {400, 476, 770}),
    ("Contournement de protection", r"bypass", {693}),
]


def kind_of(text, cwes):
    text = (text or "").lower()
    for label, pattern, _ in KINDS:
        if re.search(pattern, text):
            return label
    numbers = {int(c[4:]) for c in cwes if c[4:].isdigit()}
    return next((label for label, _, ids in KINDS if numbers & ids), "Autre")


def main():
    now = datetime.now(PARIS)
    today = now.date()
    ago = lambda days: (today - timedelta(days=days)).isoformat()
    day = lambda stamp: from_storage(stamp).astimezone(PARIS).date().isoformat()

    kev = list(csv.DictReader(io.StringIO(get(KEV_URL).decode("utf-8-sig"))))
    if len(kev) < 1500 or "dateAdded" not in kev[0]:
        sys.exit("ECHEC : catalogue KEV inattendu, ne rien publier")
    epss, epss_day = {}, None
    for back in range(8):
        date_ = today - timedelta(days=back)
        blob = get(EPSS_URL % (date_.year, date_), needed=False)
        if blob:
            for line in gzip.decompress(blob).decode().splitlines()[2:]:
                cve, value, _ = line.split(",")
                epss[cve] = float(value)
            epss_day = date_.isoformat()
            break

    raw, stamp = {}, ""
    years = {(today - timedelta(days=60)).year, today.year}
    for name in [*sorted(years), "Recent"]:  # le fichier d'une année toute neuve peut manquer
        blob = get(GH % name, needed=name != today.year or today.month > 1)
        if blob:
            data = json.loads(lzma.decompress(blob))
            stamp = max(stamp, data["timestamp"])
            for cve in data["cve_items"]:
                if cve["published"][:10] >= ago(45) or cve.get("cisaExploitAdd", "") >= ago(31):
                    raw[cve["id"]] = cve
            del data
    recent_kev = [k for k in kev if k["dateAdded"] >= ago(30)]
    for k in recent_kev:
        if k["cveID"] not in raw:
            _, year, number = k["cveID"].split("-")
            blob = get(ONE % (year, year, number[:-2], k["cveID"]), needed=False)
            if blob:
                raw[k["cveID"]] = json.loads(blob)

    matchers = MatcherSet([{"id": i, "cpes": json.dumps(s["cpes"]), "aliases": json.dumps(s["aliases"])}
                           for i, s in enumerate(SEED_PRODUCTS)])
    cves, watched = {}, {}
    for cve_id, item in raw.items():
        record = parse_cve(item)
        if record.rejected or not record.published:
            continue
        cves[cve_id] = record
        names = {SEED_PRODUCTS[i]["name"] for a in record.affected if a.status == "affected"
                 for i, _ in matchers.find(a.kind, a.source, a.part, a.vendor, a.product)}
        if names:
            watched[cve_id] = sorted(names)

    rows, exploited = [], {k["cveID"] for k in kev}
    for k in recent_kev:
        cve_id, record = k["cveID"], cves.get(k["cveID"])
        vendor, product = k["vendorProject"].strip(), k["product"].strip()
        if vendor.lower() not in product.lower():
            product = f"{vendor} {product}"
        rows.append(dict(d=k["dateAdded"], c=cve_id, p=product, s="x", v=record and record.cvss_score,
                         e=epss.get(cve_id), t=kind_of(k["vulnerabilityName"] + " " + k["shortDescription"],
                                                       record.cwes if record else []),
                         w=int(cve_id in watched), r=int(k["knownRansomwareCampaignUse"] == "Known")))
    groups = collections.defaultdict(list)
    for cve_id, names in watched.items():
        record = cves[cve_id]
        date_ = day(record.published)
        critical = (record.cvss_score or 0) >= 9 and date_ >= ago(14)
        likely = epss.get(cve_id, 0) >= 0.1 and date_ >= ago(30)
        if cve_id not in exploited and (critical or likely):
            groups[(date_, ", ".join(names), "p" if likely else "c")].append(record)
    for (date_, names, status), records in groups.items():
        records.sort(key=lambda r: (-(r.cvss_score or 0), r.cve_id))
        for batch in [records] if len(records) > 2 else [[r] for r in records]:
            kinds = collections.Counter(kind_of(r.description, r.cwes) for r in batch)
            scores = [epss[r.cve_id] for r in batch if r.cve_id in epss]
            rows.append(dict(d=date_, c=batch[0].cve_id, p=names, s=status, v=batch[0].cvss_score,
                             e=max(scores, default=None), t=kinds.most_common(1)[0][0], w=1, n=len(batch)))
    order = {"x": 0, "p": 1, "c": 2}
    rows.sort(key=lambda r: r["c"])
    rows.sort(key=lambda r: (r["d"], r["v"] or 0), reverse=True)
    rows.sort(key=lambda r: order[r["s"]])

    month = [c for c in watched if day(cves[c].published) >= ago(29)]
    level = lambda s: "Sans score" if s is None else "Critique" if s >= 9 else "Élevée" if s >= 7 else "Moyenne" if s >= 4 else "Faible"
    levels = collections.Counter(level(cves[c].cvss_score) for c in month)
    serious = collections.Counter(n for c in month if (cves[c].cvss_score or 0) >= 7 for n in watched[c])
    weeks = []
    for i in range(6):
        first, last = ago(7 * i + 6), ago(7 * i)
        weeks.append([first, last, sum(first <= day(cves[c].published) <= last for c in watched)])
    data = dict(maj=now.strftime("%d/%m/%Y à %H:%M"), maj_ms=int(now.timestamp() * 1000), nvd=format_paris(to_storage(stamp)),
                epss=epss_day, produits=len(SEED_PRODUCTS), suivies=len(month),
                gravites=[[n, levels[n]] for n in ("Critique", "Élevée", "Moyenne", "Faible", "Sans score")],
                semaines=weeks, touches=serious.most_common(7), lignes=rows)
    with open("cve.json", "w", encoding="utf-8") as f:
        f.write(json.dumps({k: v for k, v in data.items() if k != "lignes"}, ensure_ascii=False)[:-1] + ', "lignes": [\n'
                + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]}\n")
    counts = collections.Counter(r["s"] for r in rows)
    print(f"OK : {counts['x']} exploitées, {counts['p']} probables, {counts['c']} lignes critiques, {len(month)} CVE suivies en 30 jours, "
          f"NVD {data['nvd']}, EPSS {epss_day}")


main()
