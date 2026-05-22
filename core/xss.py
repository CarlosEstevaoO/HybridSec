import requests
from urllib.parse import urlencode

XSS_PAYLOADS = [
    "<script>alert(1)</script>",
    "\"><svg/onload=alert(1)>"
]


def test_xss(url, params):
    print("\n[+] Testando XSS")

    findings = []

    for param in params:
        for payload in XSS_PAYLOADS:

            try:
                target = (
                    f"{url}?"
                    f"{urlencode({param: payload})}"
                )

                response = requests.get(
                    target,
                    timeout=10
                )

                if payload in response.text:

                    print(
                        f"[XSS] "
                        f"Possível XSS em {param}"
                    )

                    findings.append({
                        "parameter": param,
                        "payload": payload
                    })

            except Exception:
                pass

    return findings