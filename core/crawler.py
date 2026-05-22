from bs4 import BeautifulSoup
from urllib.parse import urljoin
from core.requester import make_request


visited = set()



def crawl(url, depth=1):
    print("\n[+] Iniciando crawler")

    findings = []

    def _crawl(current_url, current_depth):
        if current_depth > depth:
            return

        if current_url in visited:
            return

        visited.add(current_url)

        response = make_request(current_url)

        if not response:
            return

        soup = BeautifulSoup(response.text, "html.parser")

        forms = soup.find_all("form")

        if forms:
            print(f"[FORM] {current_url} -> {len(forms)} formulário(s)")

            findings.append({})
    return findings