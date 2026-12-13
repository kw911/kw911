#!/usr/bin/env python3
"""Minimal tests for csv2md.  Run: python tools/test_csv2md.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from csv2md import csv_to_markdown  # noqa: E402


def test_basic_table():
    md = csv_to_markdown([["name", "lang"], ["kw911", "python"]])
    lines = md.splitlines()
    assert lines[0] == "| name | lang |"
    assert lines[1] == "| :--- | :--- |"
    assert lines[2] == "| kw911 | python |"


def test_pipe_escaping_and_padding():
    md = csv_to_markdown([["a", "b", "c"], ["x|y", "", "z"]])
    assert md.splitlines()[-1] == "| x\\|y |  | z |"


def test_truncation():
    md = csv_to_markdown([["h"], ["abcdefgh"]], max_width=5)
    assert md.splitlines()[-1] == "| abcd… |"


if __name__ == "__main__":
    test_basic_table()
    test_pipe_escaping_and_padding()
    test_truncation()
    print("All tests passed.")