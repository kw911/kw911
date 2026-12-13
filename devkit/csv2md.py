"""Convert CSV rows into a GitHub-flavored Markdown table."""

from __future__ import annotations

from typing import List, Optional

ALIGN = {"left": ":---", "center": ":---:", "right": "---:"}


def _clean(cell: str, max_width: Optional[int]) -> str:
    """Flatten newlines, escape pipes, strip, and optionally truncate one cell."""
    cell = cell.replace("\r\n", " ").replace("\n", " ").replace("\r", " ")
    cell = cell.replace("|", "\\|").strip()
    if max_width is not None and len(cell) > max_width:
        cell = cell[: max(0, max_width - 1)] + "…"
    return cell


def csv_to_markdown(
    rows: List[List[str]],
    align: str = "left",
    max_width: Optional[int] = None,
) -> str:
    """Render rows (first row = header) as a Markdown table."""
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    norm = [list(r) + [""] * (width - len(r)) for r in rows]
    header = [_clean(c, max_width) for c in norm[0]]
    body = [[_clean(c, max_width) for c in r] for r in norm[1:]]
    sep = ALIGN.get(align, ":---")
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join([sep] * width) + " |",
    ]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines)
