"""Convert CSV into a JSON array of objects."""

from __future__ import annotations

import csv
import io
import json


def csv_to_json(raw: str, *, delimiter: str = ",", indent: int = 2) -> str:
    """Convert CSV text with a header row into a JSON array of objects."""
    reader = csv.DictReader(io.StringIO(raw), delimiter=delimiter)
    rows = list(reader)
    return json.dumps(rows, indent=indent, ensure_ascii=False)
