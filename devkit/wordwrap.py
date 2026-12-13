"""Wrap long text to a maximum width."""

from __future__ import annotations

import textwrap
from typing import List


def wrap_text(
    text: str,
    width: int = 80,
    *,
    break_long_words: bool = False,
) -> List[str]:
    """Wrap ``text`` to ``width`` columns, preserving blank lines."""
    lines: List[str] = []
    for paragraph in text.splitlines():
        if paragraph.strip() == "":
            lines.append("")
            continue
        lines.extend(
            textwrap.wrap(
                paragraph,
                width=width,
                break_long_words=break_long_words,
                break_on_hyphens=False,
            )
        )
    return lines
