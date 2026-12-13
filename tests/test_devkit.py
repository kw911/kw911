#!/usr/bin/env python3
"""Test suite for devkit. Run: python tests/test_devkit.py (stdlib only)."""

import contextlib
import io
import json
import os
import sys
import tempfile
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from devkit import (
    b64decode,
    b64encode,
    csv_to_json,
    csv_to_markdown,
    dedupe_lines,
    file_digest,
    format_json,
    generate_uuids,
    json_to_csv,
    slugify,
    text_stats,
    wrap_text,
)
from devkit import cli


# --- csv2md ---------------------------------------------------------------
def test_csv_basic():
    md = csv_to_markdown([["name", "lang"], ["kw911", "python"]])
    lines = md.splitlines()
    assert lines[0] == "| name | lang |"
    assert lines[1] == "| :--- | :--- |"
    assert lines[2] == "| kw911 | python |"


def test_csv_pipe_escaping_and_padding():
    md = csv_to_markdown([["a", "b", "c"], ["x|y", "", "z"]])
    assert md.splitlines()[-1] == "| x\\|y |  | z |"


def test_csv_truncation_and_align():
    md = csv_to_markdown([["h"], ["abcdefgh"]], align="center", max_width=5)
    assert md.splitlines()[1] == "| :---: |"
    assert md.splitlines()[-1] == "| abcd… |"


# --- textstats ------------------------------------------------------------
def test_text_stats():
    st = text_stats("Hello world\nhello again\n").as_dict()
    assert st["lines"] == 2
    assert st["words"] == 4
    assert st["unique_words"] == 3
    assert st["chars"] == len("Hello world\nhello again\n")
    assert st["chars_no_spaces"] == len("Helloworldhelloagain")


# --- jsonfmt --------------------------------------------------------------
def test_json_minify_and_sort():
    assert format_json('{"b":1,"a":2}', minify=True, sort_keys=True) == '{"a":2,"b":1}'


def test_json_pretty():
    assert format_json('{"a":1}', indent=2) == '{\n  "a": 1\n}'


# --- dedupe ---------------------------------------------------------------
def test_dedupe_basic():
    assert dedupe_lines(["a", "b", "a", "c"]) == ["a", "b", "c"]


def test_dedupe_keep_last():
    assert dedupe_lines(["a", "b", "a", "c"], keep_last=True) == ["b", "a", "c"]


# --- hashfile -------------------------------------------------------------
def test_hashfile_sha256():
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(b"hello")
        path = fh.name
    try:
        assert file_digest(path, "sha256") == (
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        )
    finally:
        os.remove(path)


# --- slugify --------------------------------------------------------------
def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  Héllo  Wörld  ") == "hello-world"


def test_slugify_separator_and_max_length():
    assert slugify("a b c", separator="_") == "a_b_c"
    assert len(slugify("abcdefghij", max_length=5)) <= 5


# --- wordwrap -------------------------------------------------------------
def test_wordwrap():
    assert wrap_text("a b c d", 3) == ["a b", "c d"]
    assert wrap_text("line1\n\nline2", 80) == ["line1", "", "line2"]


# --- base64 ---------------------------------------------------------------
def test_base64_roundtrip():
    assert b64encode("hello") == "aGVsbG8="
    assert b64decode("aGVsbG8=") == "hello"
    assert b64decode(b64encode("中文 ok")) == "中文 ok"


# --- uuid -----------------------------------------------------------------
def test_uuid_generation():
    vals = generate_uuids(3)
    assert len(vals) == 3 and len(set(vals)) == 3
    assert all(len(v) == 36 and v.count("-") == 4 for v in vals)
    assert all(v == v.upper() for v in generate_uuids(2, upper=True))


# --- json2csv / csv2json --------------------------------------------------
def test_json_to_csv():
    out = json_to_csv('[{"a":1,"b":2},{"a":3,"c":4}]')
    lines = out.splitlines()
    assert lines[0] == "a,b,c"
    assert lines[1] == "1,2,"
    assert lines[2] == "3,,4"


def test_csv_to_json():
    rows = json.loads(csv_to_json("name,role\nAda,maintainer\n"))
    assert rows == [{"name": "Ada", "role": "maintainer"}]


# --- CLI smoke tests ------------------------------------------------------
def test_cli_csv2md():
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as fh:
        fh.write("a,b\n1,2\n")
        path = fh.name
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            code = cli.main(["csv2md", path])
    finally:
        os.remove(path)
    assert code == 0
    assert "| a | b |" in buf.getvalue()
    assert "| 1 | 2 |" in buf.getvalue()


def test_cli_slugify():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = cli.main(["slugify", "Hello, World!"])
    assert code == 0
    assert buf.getvalue().strip() == "hello-world"


if __name__ == "__main__":
    funcs = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in funcs:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception:
            failed += 1
            print(f"FAIL {fn.__name__}")
            traceback.print_exc()
    print(f"\n{len(funcs) - failed}/{len(funcs)} tests passed")
    raise SystemExit(1 if failed else 0)
