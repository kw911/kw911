"""Convert a JSON array of objects into CSV."""

from __future__ import annotations

import csv
import io
import json
from typing import Any, List


def json_to_csv(raw: str, *, delimiter: str = ",") -> str:
    """Convert a JSON array of flat objects into CSV text."""
    data: Any = json.loads(raw)
    if not isinstance(data, list) or not data:
        raise ValueError("expected a non-empty JSON array of objects")
    if not all(isinstance(row, dict) for row in data):
        raise ValueError("expected a JSON array of objects")

    fields: List[str] = []
    for row in data:
        for key in row:
            if key not in fields:
                fields.append(key)

    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=fields,
        delimiter=delimiter,
        extrasaction="ignore",
        lineterminator="\n",
    )
    writer.writeheader()
    for row in data:
        writer.writerow({key: row.get(key, "") for key in fields})
    return buffer.getvalue().rstrip("\r\n")
