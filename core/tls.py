import socket
import ssl
from urllib.parse import urlparse


def analyze_tls(url):
    print("\n[+] Analisando TLS")

    findings = {}

    try:
        parsed = urlparse(url)

        hostname = parsed.hostname

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443)) as sock:
            with context.wrap_socket(
                sock,
                server_hostname=hostname
            ) as ssock:

                findings["cipher"] = ssock.cipher()
                findings["version"] = ssock.version()

                print(f"[TLS] {ssock.version()}")

    except Exception as e:
        print(f"[-] TLS erro: {e}")

    return findings