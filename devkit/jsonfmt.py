"""Pretty-print, sort keys, or minify JSON."""

from __future__ import annotations

import json
from typing import Any, Optional


def format_json(
    raw: str,
    *,
    indent: Optional[int] = 2,
    sort_keys: bool = False,
    minify: bool = False,
) -> str:
    """Parse ``raw`` JSON and return it re-serialised."""
    data: Any = json.loads(raw)
    if minify:
        return json.dumps(data, separators=(",", ":"), sort_keys=sort_keys, ensure_ascii=False)
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)
