from bs4 import BeautifulSoup, Tag


def create_chunks(html, max_chars=6000):

    soup = BeautifulSoup(html, "html.parser")

    chunks = []
    current_chunk = ""

    def process_element(element):

        nonlocal current_chunk

        content = str(element)

        if len(content) > max_chars:

            children = [
                child for child in element.children
                if isinstance(child, Tag)
            ]

            if children:
                for child in children:
                    process_element(child)
                return

        if len(current_chunk) + len(content) > max_chars:

            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = ""

        current_chunk += content + "\n"

    for element in soup.find_all(recursive=False):
        process_element(element)

    if current_chunk:
        chunks.append(current_chunk)

    return chunks