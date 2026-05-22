from Wappalyzer import Wappalyzer, WebPage


def fingerprint(url):
    print("\n[+] Identificando tecnologias")

    try:
        webpage = WebPage.new_from_url(url)

        wappalyzer = Wappalyzer.latest()

        technologies = wappalyzer.analyze(webpage)

        for tech in technologies:
            print(f"[TECH] {tech}")

        return list(technologies)

    except Exception as e:
        print(f"[-] Erro fingerprint: {e}")
        return []