"""devkit — a small, dependency-free collection of everyday developer utilities."""

from .csv2md import csv_to_markdown
from .dedupe import dedupe_lines
from .hashfile import file_digest
from .jsonfmt import format_json
from .textstats import text_stats

__version__ = "0.1.0"

__all__ = [
    "csv_to_markdown",
    "dedupe_lines",
    "file_digest",
    "format_json",
    "text_stats",
    "__version__",
]
