import requests


def enumerate_wp_users(url):
    print("\n[+] Enumerando usuários WordPress")

    findings = []

    endpoint = (
        url.rstrip("/") +
        "/wp-json/wp/v2/users"
    )

    try:
        response = requests.get(
            endpoint,
            timeout=10
        )

        if response.status_code == 200:

            users = response.json()

            for user in users:

                name = user.get("slug")

                print(f"[USER] {name}")

                findings.append(name)

    except Exception:
        pass

    return findings