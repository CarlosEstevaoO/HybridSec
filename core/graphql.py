from core.requester import make_request


GRAPHQL_ROUTES = [
    "/graphql",
    "/api/graphql",
    "/graphiql"
]


def detect_graphql(url):
    print("\n[+] Procurando GraphQL")

    findings = []

    for route in GRAPHQL_ROUTES:
        target = url.rstrip("/") + route

        response = make_request(target)

        if response and response.status_code in [200, 400]:
            print(f"[GRAPHQL] {target}")

            findings.append(target)

    return findings