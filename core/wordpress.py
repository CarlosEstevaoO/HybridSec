from core.requester import make_request


COMMON_PLUGINS = [
    "elementor",
    "woocommerce",
    "contact-form-7"
]


def enumerate_wp_plugins(url):
    print("\n[+] Enumerando plugins WordPress")

    findings = []

    for plugin in COMMON_PLUGINS:
        target = (
            url.rstrip("/") +
            f"/wp-content/plugins/{plugin}/"
        )

        response = make_request(target)

        if response and response.status_code in [200, 403]:
            print(f"[PLUGIN] {plugin}")
            findings.append(plugin)

    return findings