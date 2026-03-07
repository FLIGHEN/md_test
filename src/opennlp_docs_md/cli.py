from __future__ import annotations

import argparse

from .fetch import fetch_html
from .save_raw import save_raw_html
from .extract import extract_main_html
from .anchors import preserve_internal_anchors
from .images import download_images_and_rewrite_html
from .convert import html_to_markdown
from .postprocess_md import postprocess_markdown
from .save_md import save_markdown

TARGET_URL = "https://opennlp.apache.org/docs/2.5.7/manual/opennlp.html"

DEFAULT_PATH_HTML = "docs/raw/opennlp.html"
DEFAULT_PATH_MD = "docs/opennlp.md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=TARGET_URL)
    ap.add_argument("--save-html", default=DEFAULT_PATH_HTML)
    ap.add_argument("--save-md", default=DEFAULT_PATH_MD)
    args = ap.parse_args()

    html = fetch_html(args.url)

    out_raw = save_raw_html(html=html, out_path=args.save_html)

    print(f"Saved .html to: {out_raw}")

    main_content = extract_main_html(html)
    clean_html = preserve_internal_anchors(main_content)

    html_with_local_images = download_images_and_rewrite_html(
        html=clean_html,
        page_url=args.url,
        images_dir="docs/images",
        md_images_path="./images",
    )

    md = html_to_markdown(html_with_local_images)
    md = postprocess_markdown(md)

    out = save_markdown(md, args.save_md)

    print(f"Saved .md to: {out}")
