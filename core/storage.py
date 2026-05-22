from core.requester import make_request


STORAGE_PATTERNS = [
    "s3.amazonaws.com",
    "storage.googleapis.com",
    "blob.core.windows.net",
    "firebaseio.com"
]


def detect_storage(url):
    print("\n[+] Procurando storages expostos")

    findings = []

    response = make_request(url)

    if not response:
        return findings

    html = response.text

    for pattern in STORAGE_PATTERNS:
        if pattern in html:
            print(f"[STORAGE] {pattern}")

            findings.append(pattern)

    return findings