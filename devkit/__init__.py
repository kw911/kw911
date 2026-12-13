"""devkit — a small, dependency-free collection of everyday developer utilities."""

from .base64codec import b64decode, b64encode
from .csv2json import csv_to_json
from .csv2md import csv_to_markdown
from .dedupe import dedupe_lines
from .hashfile import file_digest
from .json2csv import json_to_csv
from .jsonfmt import format_json
from .slugify import slugify
from .textstats import text_stats
from .uuidgen import generate_uuids
from .wordwrap import wrap_text

__version__ = "0.2.0"

__all__ = [
    "b64decode",
    "b64encode",
    "csv_to_json",
    "csv_to_markdown",
    "dedupe_lines",
    "file_digest",
    "format_json",
    "generate_uuids",
    "json_to_csv",
    "slugify",
    "text_stats",
    "wrap_text",
    "__version__",
]
