from __future__ import annotations

import pypandoc


def html_to_markdown(html: str) -> str:
    extra_args = [
        "--wrap=none",
        "--markdown-headings=atx",
    ]

    markdown = pypandoc.convert_text(
        html,
        to="gfm",
        format="html",
        extra_args=extra_args,
    )

    return markdown