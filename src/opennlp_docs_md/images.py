from __future__ import annotations

from pathlib import Path
from urllib.parse import urljoin, urlparse
import httpx
from bs4 import BeautifulSoup


def download_images_and_rewrite_html(
    html: str,
    page_url: str,
    images_dir: str = "docs/images",
    md_images_path: str = "./images",
) -> str:
    soup = BeautifulSoup(html, "lxml")

    images_path = Path(images_dir)
    images_path.mkdir(parents=True, exist_ok=True)

    headers = {
        "User-Agent": "opennlp-docs-md/0.1 (https://github.com/FLIGHEN/md_test)"
    }

    with httpx.Client(follow_redirects=True, timeout=30.0, headers=headers) as client:
        for img in soup.find_all("img"):
            src = img.get("src")
            if not src:
                continue

            absolute_url = urljoin(page_url, src)

            parsed = urlparse(absolute_url)
            filename = Path(parsed.path).name

            if not filename:
                continue

            local_file_path = images_path / filename

            if not local_file_path.exists():
                response = client.get(absolute_url)
                response.raise_for_status()
                local_file_path.write_bytes(response.content)

            img["src"] = f"{md_images_path}/{filename}"

    return str(soup)