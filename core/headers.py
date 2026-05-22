from core.requester import make_request

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy"
]


def check_security_headers(url):
    response = make_request(url)

    if not response:
        return {}

    results = {}

    print("[+] Verificando headers de segurança")

    for header in SECURITY_HEADERS:
        if header in response.headers:
            print(f"[OK] {header}")
            results[header] = "Presente"
        else:
            print(f"[MISSING] {header}")
            results[header] = "Ausente"

    return results