from bs4 import BeautifulSoup
from core.requester import make_request


SENSITIVE_FILES = [
    ".env",
    ".git/config",
    "backup.zip",
    "config.php.bak",
    "database.sql"
]


def detect_sensitive_files(url):
    print("\n[+] Procurando arquivos sensíveis")

    findings = []

    for path in SENSITIVE_FILES:
        target = url.rstrip("/") + "/" + path

        response = make_request(target)

        if response and response.status_code == 200:
            print(f"[EXPOSED] {target}")
            findings.append(target)

    return findings


def detect_forms(url):
    print("\n[+] Analisando formulários")

    response = make_request(url)

    findings = []

    if not response:
        return findings

    soup = BeautifulSoup(response.text, "html.parser")

    forms = soup.find_all("form")

    for form in forms:
        method = form.get("method", "GET").upper()

        findings.append({
            "method": method,
            "inputs": len(form.find_all("input"))
        })

        print(f"[FORM] Método={method}")

    return findings