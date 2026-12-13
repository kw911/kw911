"""Remove duplicate lines from text while preserving order."""

from __future__ import annotations

from typing import Iterable, List


def dedupe_lines(lines: Iterable[str], *, keep_last: bool = False) -> List[str]:
    """Return unique lines. By default the first occurrence is kept."""
    source = list(lines)
    if keep_last:
        source = list(reversed(source))
    seen = set()
    out: List[str] = []
    for line in source:
        key = line.rstrip("\r\n")
        if key in seen:
            continue
        seen.add(key)
        out.append(key)
    if keep_last:
        out.reverse()
    return out
