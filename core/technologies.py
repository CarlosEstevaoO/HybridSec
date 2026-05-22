from core.requester import make_request


TECH_SIGNATURES = {
    "wordpress": "wp-content",
    "laravel": "laravel",
    "php": "php",
    "nginx": "nginx",
    "apache": "apache",
    "react": "react",
    "vue": "vue"
}


def detect_technologies(url):
    print("\n[+] Detectando tecnologias")

    response = make_request(url)

    findings = []

    if not response:
        return findings

    body = response.text.lower()
    headers = str(response.headers).lower()

    for tech, signature in TECH_SIGNATURES.items():
        if signature in body or signature in headers:
            findings.append(tech)
            print(f"[TECH] {tech}")

    return findings