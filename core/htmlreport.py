from datetime import datetime


def generate_html_report(target, findings):
    filename = (
        "report_" +
        datetime.now().strftime("%Y%m%d_%H%M%S") +
        ".html"
    )

    html = f"""
    <html>
    <head>
        <title>Scanner Report</title>
    </head>

    <body>
        <h1>Relatório</h1>

        <h2>Target</h2>
        <p>{target}</p>

        <pre>{findings}</pre>
    </body>
    </html>
    """

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html)

    print(f"[+] HTML report salvo: {filename}")