"""Generate UUIDs."""

from __future__ import annotations

import uuid
from typing import List


def generate_uuids(count: int = 1, *, upper: bool = False) -> List[str]:
    """Return ``count`` random (version 4) UUID strings."""
    values = [str(uuid.uuid4()) for _ in range(max(0, count))]
    return [value.upper() for value in values] if upper else values
