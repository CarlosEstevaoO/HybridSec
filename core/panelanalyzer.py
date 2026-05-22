from bs4 import BeautifulSoup
from core.requester import make_request

PAGES = [
    "admin",
    "dashboard",
    "login",
    "wp-admin"
]


def analyze_real_panels(url):
    print("\n[+] Validando painéis reais")

    findings = []

    for page in PAGES:

        target = (
            url.rstrip("/") +
            "/" + page
        )

        response = make_request(target)

        if not response:
            continue

        if response.status_code != 200:
            continue

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        password = soup.find(
            "input",
            {"type": "password"}
        )

        if password:

            print(f"[REAL PANEL] {target}")

            findings.append(target)

    return findings