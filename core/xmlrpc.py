from core.requester import make_request


def analyze_xmlrpc(url):
    print("\n[+] Verificando XML-RPC")

    findings = {
        "enabled": False
    }

    target = url.rstrip("/") + "/xmlrpc.php"

    response = make_request(target)

    if response and response.status_code == 200:
        findings["enabled"] = True

        print("[XMLRPC] XML-RPC habilitado")

    return findings