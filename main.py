from colorama import Fore, init

from core.headers import check_security_headers
from core.sslcheck import check_ssl
from core.directories import scan_directories
from core.crawler import crawl
from core.report import generate_report
from core.logger import write_log

from core.waf import detect_waf
from core.ports import scan_ports
from core.robots import check_robots
from core.sitemap import check_sitemap
from core.cookies import analyze_cookies

from core.technologies import detect_technologies
from core.vuln_patterns import (
    detect_sensitive_files,
    detect_forms
)

from core.cves import check_known_cves
from core.wordpress import enumerate_wp_plugins

from core.uploads import detect_upload_forms
from core.wp_api import check_wp_api
from core.jsparser import parse_js_endpoints
from core.adminpanels import detect_admin_panels
from core.debug import detect_debug_endpoints

from core.params import discover_parameters
from core.tls import analyze_tls
from core.subdomains import discover_subdomains
from core.graphql import detect_graphql
from core.swagger import detect_swagger
from core.risk import calculate_risk
from core.htmlreport import generate_html_report

from core.cors import analyze_cors
from core.backups import find_backups
from core.xmlrpc import analyze_xmlrpc
from core.secrets import detect_secrets
from core.headersplus import advanced_headers
from core.storage import detect_storage

from core.sqli import test_sqli
from core.xss import test_xss
from core.gitexposure import detect_git_exposure
from core.envfiles import detect_env_files
from core.wpusers import enumerate_wp_users
from core.panelanalyzer import analyze_real_panels
from core.jwtanalyzer import detect_jwt

try:
    from core.fingerprint import fingerprint
    FINGERPRINT_AVAILABLE = True

except Exception:
    FINGERPRINT_AVAILABLE = False

init(autoreset=True)


def banner():
    print(Fore.BLUE + """
=====================================
     EDUCATIONAL WEB SCANNER
=====================================
""")


def get_target():
    while True:

        target = input(
            "[+] Digite a URL alvo: "
        ).strip()

        if (
            target.startswith("http://")
            or
            target.startswith("https://")
        ):
            return target

        print(
            "[-] URL inválida"
        )


if __name__ == "__main__":

    banner()

    target = get_target()

    findings = {}

    write_log(
        target,
        "Scanner iniciado"
    )

    print(
        "\n[+] Coletando informações...\n"
    )

    findings["headers"] = (
        check_security_headers(target)
    )

    findings["advanced_headers"] = (
        advanced_headers(target)
    )

    findings["ssl"] = (
        check_ssl(target)
    )

    findings["tls"] = (
        analyze_tls(target)
    )

    findings["waf"] = (
        detect_waf(target)
    )

    findings["ports"] = (
        scan_ports(target)
    )

    findings["cors"] = (
        analyze_cors(target)
    )

    findings["robots"] = (
        check_robots(target)
    )

    findings["sitemap"] = (
        check_sitemap(target)
    )

    findings["cookies"] = (
        analyze_cookies(target)
    )

    findings["technologies"] = (
        detect_technologies(target)
    )

    findings["storage"] = (
        detect_storage(target)
    )

    findings["secrets"] = (
        detect_secrets(target)
    )

    findings["sensitive_files"] = (
        detect_sensitive_files(target)
    )

    findings["backups"] = (
        find_backups(target)
    )

    findings["forms"] = (
        detect_forms(target)
    )

    findings["uploads"] = (
        detect_upload_forms(target)
    )

    findings["wp_api"] = (
        check_wp_api(target)
    )

    findings["xmlrpc"] = (
        analyze_xmlrpc(target)
    )

    findings["wordpress_plugins"] = (
        enumerate_wp_plugins(target)
    )

    findings["cves"] = (
        check_known_cves(
            findings["technologies"]
        )
    )

    findings["js_endpoints"] = (
        parse_js_endpoints(target)
    )

    findings["parameters"] = (
        discover_parameters(target)
    )

    findings["graphql"] = (
        detect_graphql(target)
    )

    findings["swagger"] = (
        detect_swagger(target)
    )

    findings["subdomains"] = (
        discover_subdomains(target)
    )

    findings["admin_panels"] = (
        detect_admin_panels(target)
    )

    findings["real_panels"] = (
        analyze_real_panels(target)
    )

    findings["debug_endpoints"] = (
        detect_debug_endpoints(target)
    )

    findings["git_exposure"] = (
        detect_git_exposure(target)
    )

    findings["env_files"] = (
        detect_env_files(target)
    )

    findings["jwt"] = (
        detect_jwt(target)
    )

    findings["wp_users"] = (
        enumerate_wp_users(target)
    )

    findings["sqli"] = (
        test_sqli(
            target,
            findings["parameters"]
        )
    )

    findings["xss"] = (
        test_xss(
            target,
            findings["parameters"]
        )
    )

    if FINGERPRINT_AVAILABLE:

        findings["fingerprint"] = (
            fingerprint(target)
        )

    else:

        findings["fingerprint"] = []

        print(
            "[-] Fingerprint desativado"
        )

    findings["directories"] = (
        scan_directories(target)
    )

    findings["crawler"] = (
        crawl(target)
    )

    findings["risk"] = (
        calculate_risk(findings)
    )

    generate_report(
        target,
        findings
    )

    generate_html_report(
        target,
        findings
    )

    write_log(
        target,
        "Scanner finalizado"
    )

    print(
        "\n[+] Scan finalizado "
        "com sucesso"
    )