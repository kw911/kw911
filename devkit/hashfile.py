"""Compute a cryptographic digest of a file."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Union


def file_digest(
    path: Union[str, Path],
    algorithm: str = "sha256",
    chunk_size: int = 1 << 16,
) -> str:
    """Return the hex digest of ``path`` using ``algorithm`` (default sha256)."""
    digest = hashlib.new(algorithm)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()
