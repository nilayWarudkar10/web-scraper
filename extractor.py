from bs4 import BeautifulSoup
from urllib.parse import urljoin


def extract_data(html, rules, url):

    soup = BeautifulSoup(html, "html.parser")

    row_selector = rules.get("row_selector")

    fields = rules.get("fields", [])

    if not row_selector or not fields:
        return []

    rows = soup.select(row_selector)

    records = []

    for row in rows:

        record = {}

        for field in fields:

            name = field["name"]
            selector = field["selector"]
            attribute = field.get("attribute", "text")

            element = (
                row.select_one(selector)
                if selector else row
            )

            if element is None:

                record[name] = None

            elif attribute == "text":

                record[name] = element.get_text(
                    " ",
                    strip=True
                )

            else:

                value = element.get(attribute)

                if isinstance(value, list):
                    value = " ".join(value)

                if value and attribute in ["href", "src"]:
                    value = urljoin(url, value)

                record[name] = value

        if any(
            value is not None and value != ""
            for value in record.values()
        ):
            records.append(record)

    return records