from core.requester import make_request


def analyze_cors(url):
    print("\n[+] Analisando CORS")

    findings = {}

    response = make_request(url)

    if not response:
        return findings

    headers = response.headers

    allow_origin = headers.get(
        "Access-Control-Allow-Origin"
    )

    allow_credentials = headers.get(
        "Access-Control-Allow-Credentials"
    )

    findings["allow_origin"] = allow_origin
    findings["allow_credentials"] = allow_credentials

    if allow_origin == "*":
        print("[CORS] Wildcard detectado")

    if allow_credentials == "true":
        print("[CORS] Credentials habilitado")

    return findings