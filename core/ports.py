import socket
from urllib.parse import urlparse


COMMON_PORTS = [
    21,
    22,
    25,
    53,
    80,
    110,
    143,
    443,
    3306,
    8080
]


def scan_ports(url):
    print("\n[+] Escaneando portas")

    parsed = urlparse(url)

    host = parsed.hostname

    open_ports = []

    for port in COMMON_PORTS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"[OPEN] Porta {port}")
            open_ports.append(port)

        sock.close()

    return open_ports