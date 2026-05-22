import os
import socket
from datetime import datetime
from urllib.parse import urlparse


LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "log.txt")


def ensure_log_dir():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)


def resolve_ip(hostname):
    try:
        return socket.gethostbyname(hostname)
    except Exception:
        return "N/A"


def extract_port(parsed_url):
    if parsed_url.port:
        return parsed_url.port

    if parsed_url.scheme == "https":
        return 443

    return 80


def write_log(target, message):
    ensure_log_dir()

    parsed = urlparse(target)

    hostname = parsed.hostname or "N/A"
    ip_address = resolve_ip(hostname)
    port = extract_port(parsed)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = (
        f"[{timestamp}] "
        f"HOST={hostname} | "
        f"IP={ip_address} | "
        f"PORT={port} | "
        f"EVENT={message}\n"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(log_entry)