import json
from datetime import datetime


def generate_report(target, findings):
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    data = {
        "target": target,
        "generated_at": str(datetime.now()),
        "findings": findings
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"\n[+] Relatório salvo: {filename}")