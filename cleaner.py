from bs4 import BeautifulSoup

def clean_html(html):
    
    soup = BeautifulSoup(html, "html.parser")

    unwanted_tags = [
        "script",
        "style",
        "noscript",
        "header",
        "footer",
        "nav",
        "aside",
        "svg",
        "iframe"
    ]

    for tag in soup.find_all(unwanted_tags):
        tag.decompose()

    content  = soup.find("main") or soup.body or soup

    cleanedHtml = str(content)

    return cleanedHtml    

