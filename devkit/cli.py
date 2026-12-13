"""Command-line entry point for devkit."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from typing import List, Optional

from . import __version__
from .base64codec import b64decode, b64encode
from .csv2json import csv_to_json
from .csv2md import ALIGN, csv_to_markdown
from .dedupe import dedupe_lines
from .hashfile import file_digest
from .json2csv import json_to_csv
from .jsonfmt import format_json
from .slugify import slugify
from .textstats import text_stats
from .uuidgen import generate_uuids
from .wordwrap import wrap_text


def _read(path: Optional[str]) -> str:
    """Read a file (UTF-8 with BOM tolerance) or stdin."""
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

    p = sub.add_parser("csv2md", help="Convert CSV to a Markdown table")
    p.add_argument("file", nargs="?", help="CSV file (default: stdin)")
    p.add_argument("--align", choices=list(ALIGN), default="left")
    p.add_argument("--max-width", type=int, default=None)

    p = sub.add_parser("textstats", help="Count lines/words/chars of text")
    p.add_argument("file", nargs="?", help="Text file (default: stdin)")

    p = sub.add_parser("jsonfmt", help="Pretty-print, sort, or minify JSON")
    p.add_argument("file", nargs="?", help="JSON file (default: stdin)")
    p.add_argument("--indent", type=int, default=2)
    p.add_argument("--sort-keys", action="store_true")
    p.add_argument("--minify", action="store_true")

    p = sub.add_parser("dedupe", help="Remove duplicate lines, keep order")
    p.add_argument("file", nargs="?", help="Text file (default: stdin)")
    p.add_argument("--keep-last", action="store_true")

    p = sub.add_parser("hashfile", help="Compute a file digest")
    p.add_argument("file")
    p.add_argument("--algo", default="sha256")

    p = sub.add_parser("slugify", help="Turn text into a URL-friendly slug")
    p.add_argument("text", nargs="?", help="Text (default: stdin)")
    p.add_argument("--separator", default="-")
    p.add_argument("--max-length", type=int, default=None)

    p = sub.add_parser("wordwrap", help="Wrap text to a maximum width")
    p.add_argument("file", nargs="?", help="Text file (default: stdin)")
    p.add_argument("--width", type=int, default=80)

    p = sub.add_parser("base64", help="Base64-encode or decode text")
    p.add_argument("file", nargs="?", help="File (default: stdin)")
    p.add_argument("--decode", action="store_true")

    p = sub.add_parser("uuid", help="Generate UUIDs")
    p.add_argument("--count", type=int, default=1)
    p.add_argument("--upper", action="store_true")

    p = sub.add_parser("json2csv", help="Convert a JSON array of objects to CSV")
    p.add_argument("file", nargs="?", help="JSON file (default: stdin)")
    p.add_argument("--delimiter", default=",")

    p = sub.add_parser("csv2json", help="Convert CSV to a JSON array of objects")
    p.add_argument("file", nargs="?", help="CSV file (default: stdin)")
    p.add_argument("--delimiter", default=",")
    p.add_argument("--indent", type=int, default=2)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    cmd = args.command

    if cmd == "csv2md":
        if args.file and args.file != "-":
            with open(args.file, newline="", encoding="utf-8-sig") as fh:
                rows = list(csv.reader(fh))
        else:
            rows = list(csv.reader(io.StringIO(sys.stdin.read())))
        out = csv_to_markdown(rows, align=args.align, max_width=args.max_width)
        if out:
            print(out)

    elif cmd == "textstats":
        print(json.dumps(text_stats(_read(args.file)).as_dict(), indent=2))

    elif cmd == "jsonfmt":
        print(
            format_json(
                _read(args.file),
                indent=args.indent,
                sort_keys=args.sort_keys,
                minify=args.minify,
            )
        )

    elif cmd == "dedupe":
        for line in dedupe_lines(_read(args.file).splitlines(), keep_last=args.keep_last):
            print(line)

    elif cmd == "hashfile":
        print(file_digest(args.file, args.algo))

    elif cmd == "slugify":
        source = args.text if args.text is not None else _read(None)
        print(slugify(source, separator=args.separator, max_length=args.max_length))

    elif cmd == "wordwrap":
        print("\n".join(wrap_text(_read(args.file), width=args.width)))

    elif cmd == "base64":
        data = _read(args.file)
        print(b64decode(data) if args.decode else b64encode(data))

    elif cmd == "uuid":
        for value in generate_uuids(args.count, upper=args.upper):
            print(value)

    elif cmd == "json2csv":
        print(json_to_csv(_read(args.file), delimiter=args.delimiter))

    elif cmd == "csv2json":
        print(csv_to_json(_read(args.file), delimiter=args.delimiter, indent=args.indent))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
