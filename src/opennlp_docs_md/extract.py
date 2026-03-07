from __future__ import annotations

from bs4 import BeautifulSoup


def extract_main_html(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    root = soup.body or soup

    for t in list(root.find_all("div")):
        t.unwrap()

    cleaned = str(root)

    return cleaned
