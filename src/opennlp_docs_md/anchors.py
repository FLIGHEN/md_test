from __future__ import annotations

from bs4 import BeautifulSoup


def preserve_internal_anchors(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    for span in soup.find_all("span"):
        anchor_id = span.get("id")
        if not anchor_id:
            continue

        if not span.get_text(strip=True) and not span.find():
            anchor = soup.new_tag("a", id=anchor_id)
            span.replace_with(anchor)

    return str(soup)