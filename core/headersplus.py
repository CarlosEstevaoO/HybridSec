from core.requester import make_request


SECURITY_HEADERS = [
    "Permissions-Policy",
    "Cross-Origin-Embedder-Policy",
    "Cross-Origin-Opener-Policy",
    "Cross-Origin-Resource-Policy"
]


def advanced_headers(url):
    print("\n[+] Verificando headers avançados")

    findings = {}

    response = make_request(url)

    if not response:
        return findings

    headers = response.headers

    for header in SECURITY_HEADERS:
        if header in headers:
            findings[header] = "Presente"
            print(f"[OK] {header}")

        else:
            findings[header] = "Ausente"
            print(f"[MISSING] {header}")

    return findings