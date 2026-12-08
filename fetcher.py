import httpx

def fetch_website(url):

    try:
        response = httpx.get(
            url,
            timeout=30,
            follow_redirects=True
        )

        print("Script status : " , response.status_code)
        response.raise_for_status()

        return response.text

    except httpx.HTTPError as e:
        print("Website fetching failed:", e)
        return None