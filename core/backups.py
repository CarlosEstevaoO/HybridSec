from core.requester import make_request


BACKUP_FILES = [
    ".env",
    ".git/config",
    "backup.zip",
    "site.zip",
    "db.sql",
    "database.sql",
    "config.php.bak",
    "wp-config.php.bak",
    "backup.tar.gz"
]


def find_backups(url):
    print("\n[+] Procurando backups")

    findings = []

    for item in BACKUP_FILES:
        target = url.rstrip("/") + "/" + item

        response = make_request(target)

        if response and response.status_code == 200:
            print(f"[BACKUP] {target}")

            findings.append(target)

    return findings