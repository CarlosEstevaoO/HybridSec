from core.requester import make_request


def check_robots(url):

    print("\n[+] Verificando robots.txt")

    findings = {
        "disallow": [],
        "allow": [],
        "sitemaps": []
    }

    target = (
        url.rstrip("/") +
        "/robots.txt"
    )

    response = make_request(target)

    if not response:
        return findings

    if response.status_code != 200:
        return findings

    print("[FOUND] robots.txt encontrado")

    lines = response.text.splitlines()

    for line in lines:

        line = line.strip()

        if line.startswith("Disallow:"):

            value = (
                line.replace(
                    "Disallow:",
                    ""
                ).strip()
            )

            findings["disallow"].append(value)

            print(f"[DISALLOW] {value}")

        elif line.startswith("Allow:"):

            value = (
                line.replace(
                    "Allow:",
                    ""
                ).strip()
            )

            findings["allow"].append(value)

            print(f"[ALLOW] {value}")

        elif line.startswith("Sitemap:"):

            value = (
                line.replace(
                    "Sitemap:",
                    ""
                ).strip()
            )

            findings["sitemaps"].append(value)

            print(f"[SITEMAP] {value}")

    return findings