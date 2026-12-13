"""Command-line entry point for devkit."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from typing import List, Optional

from . import __version__
from .csv2md import ALIGN, csv_to_markdown
from .dedupe import dedupe_lines
from .hashfile import file_digest
from .jsonfmt import format_json
from .textstats import text_stats


def _read(path: Optional[str]) -> str:
    if path and path != "-":
        with open(path, encoding="utf-8-sig") as fh:
            return fh.read()
    data = sys.stdin.buffer.read()
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("gbk", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="devkit",
        description="Everyday developer utilities in one small, dependency-free CLI.",
    )
    parser.add_argument("--version", action="version", version=f"devkit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    csv_p = sub.add_parser("csv2md", help="Convert CSV to a Markdown table")
    csv_p.add_argument("file", nargs="?", help="CSV file (default: stdin)")
    csv_p.add_argument("--align", choices=list(ALIGN), default="left")
    csv_p.add_argument("--max-width", type=int, default=None)

    stats_p = sub.add_parser("textstats", help="Count lines/words/chars of text")
    stats_p.add_argument("file", nargs="?", help="Text file (default: stdin)")

    json_p = sub.add_parser("jsonfmt", help="Pretty-print, sort, or minify JSON")
    json_p.add_argument("file", nargs="?", help="JSON file (default: stdin)")
    json_p.add_argument("--indent", type=int, default=2)
    json_p.add_argument("--sort-keys", action="store_true")
    json_p.add_argument("--minify", action="store_true")

    dedupe_p = sub.add_parser("dedupe", help="Remove duplicate lines, keep order")
    dedupe_p.add_argument("file", nargs="?", help="Text file (default: stdin)")
    dedupe_p.add_argument("--keep-last", action="store_true")

    hash_p = sub.add_parser("hashfile", help="Compute a file digest")
    hash_p.add_argument("file")
    hash_p.add_argument("--algo", default="sha256")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "csv2md":
        if args.file and args.file != "-":
            with open(args.file, newline="", encoding="utf-8-sig") as fh:
                rows = list(csv.reader(fh))
        else:
            rows = list(csv.reader(io.StringIO(sys.stdin.read())))
        out = csv_to_markdown(rows, align=args.align, max_width=args.max_width)
        if out:
            print(out)

    elif args.command == "textstats":
        print(json.dumps(text_stats(_read(args.file)).as_dict(), indent=2))

    elif args.command == "jsonfmt":
        print(
            format_json(
                _read(args.file),
                indent=args.indent,
                sort_keys=args.sort_keys,
                minify=args.minify,
            )
        )

    elif args.command == "dedupe":
        for line in dedupe_lines(_read(args.file).splitlines(), keep_last=args.keep_last):
            print(line)

    elif args.command == "hashfile":
        print(file_digest(args.file, args.algo))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
