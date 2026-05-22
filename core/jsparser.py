import re
from bs4 import BeautifulSoup

from core.requester import make_request


ENDPOINT_PATTERNS = [
    r"/api/[a-zA-Z0-9_/.-]+",
    r"/admin/[a-zA-Z0-9_/.-]+",
    r"/upload/[a-zA-Z0-9_/.-]+"
]


def parse_js_endpoints(url):
    print("\n[+] Procurando endpoints JavaScript")

    findings = []

    response = make_request(url)

    if not response:
        return findings

    soup = BeautifulSoup(response.text, "html.parser")

    scripts = soup.find_all("script")

    for script in scripts:
        src = script.get("src")

        if not src:
            continue

        if src.startswith("/"):
            js_url = url.rstrip("/") + src
        else:
            js_url = src

        js_response = make_request(js_url)

        if not js_response:
            continue

        content = js_response.text

        for pattern in ENDPOINT_PATTERNS:
            matches = re.findall(pattern, content)

            for match in matches:
                if match not in findings:
                    findings.append(match)

                    print(f"[ENDPOINT] {match}")

    return findings