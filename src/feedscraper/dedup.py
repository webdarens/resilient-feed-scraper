from __future__ import annotations

import hashlib
import re

RE_URL = re.compile(r"https?://\S+|@[a-z0-9_]+", re.I)
RE_NON_ALNUM = re.compile(r"[^a-zа-яё0-9]+", re.I)


def content_fingerprint(title: str, body: str) -> str:
    """Normalize post text by stripping URLs/@mentions so cross-posted mirrors deduplicate cleanly."""
    raw = f"{title} {body[:300]}".lower()
    raw = RE_URL.sub(" ", raw)
    norm = RE_NON_ALNUM.sub("", raw)[:180]
    if len(norm) < 20:
        return ""
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:20]
