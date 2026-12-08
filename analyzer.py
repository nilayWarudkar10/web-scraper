from bs4 import BeautifulSoup
from collections import defaultdict


def analyze_website(html):

    soup = BeautifulSoup(html, "html.parser")

    groups = defaultdict(list)

    for tag in soup.find_all(
        ["div", "article", "li", "tr", "section"]
    ):

        classes = tag.get("class", [])

        if not classes:
            continue

        signature = (
            tag.name,
            tuple(sorted(classes))
        )

        groups[signature].append(tag)

    candidates = []

    for signature, elements in groups.items():

        if len(elements) < 3:
            continue

        sample = "\n".join(
            str(element)
            for element in elements[:2]
        )

        candidates.append({
            "tag": signature[0],
            "classes": list(signature[1]),
            "count": len(elements),
            "sample": sample[:3000]
        })

    candidates.sort(
        key=lambda item: item["count"],
        reverse=True
    )

    return candidates[:8]