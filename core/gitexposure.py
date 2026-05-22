from core.requester import make_request

GIT_FILES = [
    ".git/",
    ".git/config",
    ".svn/",
    ".hg/"
]


def detect_git_exposure(url):
    print("\n[+] Procurando exposição Git")

    findings = []

    for item in GIT_FILES:
        target = (
            url.rstrip("/") + "/" + item
        )

        response = make_request(target)

        if response and response.status_code == 200:

            print(f"[GIT] {target}")

            findings.append(target)

    return findings