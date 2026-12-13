#!/usr/bin/env python3
"""csv2md — convert a CSV file into a GitHub-flavored Markdown table.

Dependency-free (standard library only).

Usage:
    python tools/csv2md.py input.csv
    cat input.csv | python tools/csv2md.py
    python tools/csv2md.py input.csv --align center --max-width 20
"""
from __future__ import annotations

import argparse
import csv
import sys
from typing import List, Optional

ALIGN = {"left": ":---", "center": ":---:", "right": "---:"}


def _clean(cell: str, max_width: Optional[int]) -> str:
    """Flatten newlines, escape pipes, strip, and optionally truncate one cell."""
    cell = cell.replace("\r\n", " ").replace("\n", " ").replace("\r", " ")
    cell = cell.replace("|", "\\|").strip()
    if max_width is not None and len(cell) > max_width:
        cell = cell[: max(0, max_width - 1)] + "…"
    return cell


def csv_to_markdown(rows: List[List[str]], align: str = "left",
                    max_width: Optional[int] = None) -> str:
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


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Convert CSV to a Markdown table.")
    parser.add_argument("csv_file", nargs="?", help="CSV path (default: stdin)")
    parser.add_argument("--align", choices=list(ALIGN), default="left")
    parser.add_argument("--max-width", type=int, default=None,
                        help="Truncate cells longer than N characters")
    args = parser.parse_args(argv)

    if args.csv_file:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.reader(fh))
    else:
        rows = list(csv.reader(sys.stdin))

    table = csv_to_markdown(rows, align=args.align, max_width=args.max_width)
    if table:
        print(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())