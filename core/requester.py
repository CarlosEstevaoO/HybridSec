import requests
import urllib3

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "EducationalScanner/1.0"
    )
}


def make_request(url):

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=5,
            verify=False,
            allow_redirects=True
        )

        return response

    except requests.exceptions.Timeout:

        print(f"[-] Timeout: {url}")

    except requests.exceptions.ConnectionError:

        print(f"[-] Connection error: {url}")

    except Exception as error:

        print(f"[-] Erro: {error}")

    return None