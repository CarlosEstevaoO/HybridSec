from core.requester import make_request


COMMON_ADMIN_ROUTES = [
    "/admin",
    "/dashboard",
    "/administrator",
    "/cpanel",
    "/panel",
    "/login",
    "/admin/login",
    "/wp-admin"
]


def detect_admin_panels(url):
    print("\n[+] Procurando painéis administrativos")

    findings = []

    for route in COMMON_ADMIN_ROUTES:
        target = url.rstrip("/") + route

        response = make_request(target)

        if response and response.status_code in [200, 401, 403]:
            print(
                f"[ADMIN] {target} "
                f"({response.status_code})"
            )

            findings.append({
                "url": target,
                "status": response.status_code
            })

    return findings