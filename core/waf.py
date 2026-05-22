from core.requester import make_request


WAF_SIGNATURES = {
    "cloudflare": "cloudflare",
    "akamai": "akamai",
    "sucuri": "sucuri",
    "imperva": "imperva",
    "aws": "aws",
    "f5": "big-ip"
}


def detect_waf(url):
    print("\n[+] Detectando WAF")

    response = make_request(url)

    if not response:
        return "Desconhecido"

    headers = str(response.headers).lower()

    detected = []

    for waf, signature in WAF_SIGNATURES.items():
        if signature in headers:
            detected.append(waf)
            print(f"[WAF] {waf}")

    if not detected:
        print("[-] Nenhum WAF detectado")
        return []

    return detected