from bs4 import BeautifulSoup
from core.requester import make_request


UPLOAD_KEYWORDS = [
    "upload",
    "file",
    "image",
    "avatar",
    "attachment"
]


COMMON_UPLOAD_ROUTES = [
    "/upload",
    "/uploads",
    "/file-upload",
    "/admin/upload",
    "/media/upload",
    "/api/upload"
]


def detect_upload_forms(url):
    print("\n[+] Procurando páginas de upload")

    findings = []

    # Rotas comuns
    for route in COMMON_UPLOAD_ROUTES:
        target = url.rstrip("/") + route

        response = make_request(target)

        if response and response.status_code == 200:
            print(f"[UPLOAD_ROUTE] {target}")

            findings.append({
                "type": "route",
                "url": target
            })

    # Página principal
    response = make_request(url)

    if not response:
        return findings

    soup = BeautifulSoup(response.text, "html.parser")

    forms = soup.find_all("form")

    for form in forms:
        file_inputs = form.find_all(
            "input",
            {"type": "file"}
        )

        if file_inputs:
            action = form.get("action", "N/A")

            print(f"[UPLOAD_FORM] {action}")

            findings.append({
                "type": "form",
                "action": action,
                "inputs": len(file_inputs)
            })

    return findings