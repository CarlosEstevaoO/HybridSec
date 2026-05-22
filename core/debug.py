from core.requester import make_request


DEBUG_ROUTES = [
    "/debug",
    "/phpinfo.php",
    "/server-status",
    "/info.php",
    "/.env"
]


def detect_debug_endpoints(url):
    print("\n[+] Procurando endpoints debug")

    findings = []

    for route in DEBUG_ROUTES:
        target = url.rstrip("/") + route

        response = make_request(target)

        if response and response.status_code == 200:
            print(f"[DEBUG] {target}")

            findings.append(target)

    return findings