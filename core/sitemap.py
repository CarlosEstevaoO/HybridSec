from core.requester import make_request


def check_sitemap(url):
    print("\n[+] Verificando sitemap.xml")

    sitemap_url = url.rstrip("/") + "/sitemap.xml"

    response = make_request(sitemap_url)

    if response and response.status_code == 200:
        print("[FOUND] sitemap.xml encontrado")

        return response.text

    print("[-] sitemap.xml não encontrado")

    return ""