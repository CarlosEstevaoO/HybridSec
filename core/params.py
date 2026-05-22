import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from core.requester import make_request


PARAM_PATTERNS = [
    r'\?([a-zA-Z0-9_\-]+)=',
    r'&([a-zA-Z0-9_\-]+)='
]


COMMON_PARAMS = [
    "id",
    "page",
    "file",
    "search",
    "query",
    "redirect",
    "url",
    "next"
]


def discover_parameters(url):
    print("\n[+] Descobrindo parâmetros")

    findings = []

    response = make_request(url)

    if not response:
        return findings

    html = response.text

    for pattern in PARAM_PATTERNS:
        matches = re.findall(pattern, html)

        for match in matches:
            if match not in findings:
                findings.append(match)
                print(f"[PARAM] {match}")

    soup = BeautifulSoup(html, "html.parser")

    links = soup.find_all("a")

    for link in links:
        href = link.get("href")

        if not href:
            continue

        full = urljoin(url, href)

        for param in COMMON_PARAMS:
            if f"{param}=" in full:
                if param not in findings:
                    findings.append(param)
                    print(f"[PARAM] {param}")

    return findings