import requests


def web_search(query):

    url = "https://api.duckduckgo.com/"

    params = {
        "q": query,
        "format": "json"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        data = response.json()

        return {
            "result":
            data.get("AbstractText")
            or data.get("Answer")
            or ""
        }

    except Exception as e:

        return {
            "error": str(e)
        }