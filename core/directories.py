from core.requester import make_request


COMMON_DIRS = [
    "admin",
    "backup",
    "dashboard",
    "panel",
    "uploads",
    "api",
    ".git",
    "config",
    "test"
]



def scan_directories(url):
    print("\n[+] Verificando diretórios comuns")

    findings = []

    for directory in COMMON_DIRS:
        target = f"{url.rstrip('/')}/{directory}"

        response = make_request(target)

        if response and response.status_code in [200, 301, 302, 403]:
            print(f"[FOUND] {target} ({response.status_code})")
            findings.append({
                "url": target,
                "status": response.status_code
            })

    return findings