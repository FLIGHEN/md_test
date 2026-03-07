from __future__ import annotations

import httpx

def fetch_html(url: str) -> str:
    headers = {
        "User-Agent": "opennlp-docs-md/0.1 (https://github.com/FLIGHEN/md_test)"
    }
    with httpx.Client(follow_redirects=True, timeout=30.0, headers=headers) as client:
        r = client.get(url)
        r.raise_for_status()
        return r.text