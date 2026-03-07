from __future__ import annotations

import re


def replace_span_ids(md: str) -> str:
    pattern = re.compile(
        r'<span\s+id="([^"]+)"\s*>\s*</span>',
        flags=re.IGNORECASE,
    )

    return pattern.sub(r'<a id="\1"></a>', md)


def unwrap_span_classes(md: str) -> str:
    pattern = re.compile(
        r'<span\s+class="[^"]+"\s*>(.*?)</span>',
        flags=re.IGNORECASE | re.DOTALL,
    )
    return pattern.sub(r'\1', md)


def convert_html_links_to_markdown(md: str) -> str:
    pattern = re.compile(
        r'<a\s+href="([^"]+)"\s*>(.*?)</a>',
        flags=re.IGNORECASE | re.DOTALL,
    )

    def repl(match: re.Match[str]) -> str:
        href = match.group(1).strip()
        text = match.group(2).strip()

        if not text:
            return match.group(0)

        return f"[{text}]({href})"

    return pattern.sub(repl, md)


def postprocess_markdown(md: str) -> str:
    md = replace_span_ids(md)
    md = convert_html_links_to_markdown(md)
    md = unwrap_span_classes(md)
    return md