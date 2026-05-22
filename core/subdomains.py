from core.requester import make_request


COMMON_SUBDOMAINS = [
    "api",
    "admin",
    "dev",
    "test",
    "staging",
    "cdn",
    "mail"
]


def discover_subdomains(domain):
    print("\n[+] Descobrindo subdomínios")

    findings = []

    clean = (
        domain
        .replace("https://", "")
        .replace("http://", "")
        .split("/")[0]
    )

    for sub in COMMON_SUBDOMAINS:
        target = f"https://{sub}.{clean}"

        response = make_request(target)

        if response:
            print(f"[SUBDOMAIN] {target}")
            findings.append(target)

    return findings