import re
from core.requester import make_request

JWT_REGEX = r'eyJ[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+'


def detect_jwt(url):
    print("\n[+] Procurando JWTs")

    findings = []

    response = make_request(url)

    if not response:
        return findings

    matches = re.findall(
        JWT_REGEX,
        response.text
    )

    for token in matches:

        print("[JWT] Token encontrado")

        findings.append(token)

    return findings