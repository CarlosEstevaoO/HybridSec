from core.requester import make_request


SWAGGER_ROUTES = [
    "/swagger",
    "/swagger.json",
    "/api-docs",
    "/openapi.json"
]


def detect_swagger(url):
    print("\n[+] Procurando Swagger/OpenAPI")

    findings = []

    for route in SWAGGER_ROUTES:
        target = url.rstrip("/") + route

        response = make_request(target)

        if response and response.status_code == 200:
            print(f"[SWAGGER] {target}")

            findings.append(target)

    return findings