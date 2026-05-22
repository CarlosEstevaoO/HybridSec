from core.requester import make_request


def analyze_cookies(url):
    print("\n[+] Analisando cookies")

    response = make_request(url)

    findings = []

    if not response:
        return findings

    cookies = response.cookies

    for cookie in cookies:
        insecure = []

        if not cookie.secure:
            insecure.append("Secure ausente")

        if not cookie.has_nonstandard_attr("HttpOnly"):
            insecure.append("HttpOnly ausente")

        if insecure:
            print(f"[COOKIE] {cookie.name} -> {', '.join(insecure)}")

            findings.append({
                "cookie": cookie.name,
                "issues": insecure
            })

    return findings