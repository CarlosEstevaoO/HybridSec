from core.requester import make_request

ENV_FILES = [
    ".env",
    ".env.dev",
    ".env.prod",
    "docker-compose.yml",
    "config.json"
]


def detect_env_files(url):
    print("\n[+] Procurando .env")

    findings = []

    for item in ENV_FILES:
        target = (
            url.rstrip("/") + "/" + item
        )

        response = make_request(target)

        if response and response.status_code == 200:

            print(f"[ENV] {target}")

            findings.append(target)

    return findings