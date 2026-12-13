"""Turn text into a URL-friendly slug."""

from __future__ import annotations

import re
import unicodedata
from typing import Optional


def slugify(
    text: str,
    *,
    separator: str = "-",
    max_length: Optional[int] = None,
) -> str:
    """Return a lowercase, ASCII, hyphen-separated slug of ``text``."""
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    ascii_text = re.sub(r"[^\w\s-]", "", ascii_text).strip().lower()
    ascii_text = re.sub(r"[\s_-]+", separator, ascii_text)
    ascii_text = re.sub(r"^" + re.escape(separator) + r"+|" + re.escape(separator) + r"+$", "", ascii_text)
    if max_length is not None and len(ascii_text) > max_length:
        ascii_text = ascii_text[:max_length].rstrip(separator)
    return ascii_text
