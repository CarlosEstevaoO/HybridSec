import re

from core.requester import make_request


SECRET_PATTERNS = [
    r'AIza[0-9A-Za-z\\-_]{35}',
    r'sk_live_[0-9a-zA-Z]{24}',
    r'EAACEdEose0cBA[0-9A-Za-z]+',
    r'AKIA[0-9A-Z]{16}',
    r'-----BEGIN PRIVATE KEY-----'
]


def detect_secrets(url):
    print("\n[+] Procurando secrets")

    findings = []

    response = make_request(url)

    if not response:
        return findings

    html = response.text

    for pattern in SECRET_PATTERNS:
        matches = re.findall(pattern, html)

        for match in matches:
            print("[SECRET] Possível secret detectado")

            findings.append(match)

    return findings