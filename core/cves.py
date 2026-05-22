KNOWN_CVES = {
    "wordpress": [
        "Verificar versão do WordPress",
        "Checar plugins vulneráveis"
    ],
    "php": [
        "Verificar versão do PHP"
    ]
}


def check_known_cves(technologies):
    print("\n[+] Procurando CVEs conhecidas")

    findings = {}

    for tech in technologies:
        if tech in KNOWN_CVES:
            findings[tech] = KNOWN_CVES[tech]

            print(f"[CVE] Possíveis verificações para {tech}")

    return findings