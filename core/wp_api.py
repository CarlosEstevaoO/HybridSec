from core.requester import make_request


def check_wp_api(url):
    print("\n[+] Verificando WordPress REST API")

    target = url.rstrip("/") + "/wp-json/"

    response = make_request(target)

    if response and response.status_code == 200:
        print("[FOUND] WordPress REST API")

        return {
            "enabled": True,
            "endpoint": target
        }

    return {
        "enabled": False
    }