from __future__ import annotations

import html
import re

RE_TAGS = re.compile(r"<[^>]+>")
RE_SPACE = re.compile(r"\s+")


def clean_html_text(raw: str) -> str:
    txt = html.unescape(raw or "")
    txt = RE_TAGS.sub(" ", txt)
    return RE_SPACE.sub(" ", txt).strip()
