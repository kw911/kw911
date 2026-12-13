"""Base64 encode and decode text."""

from __future__ import annotations

import base64


def b64encode(text: str) -> str:
    """Encode ``text`` (UTF-8) to a Base64 string."""
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def b64decode(data: str) -> str:
    """Decode a Base64 string back to UTF-8 text."""
    return base64.b64decode(data.strip().encode("ascii")).decode("utf-8")
