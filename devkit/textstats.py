"""Count lines, words, characters and unique words in a block of text."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class TextStats:
    lines: int
    words: int
    chars: int
    chars_no_spaces: int
    unique_words: int

    def as_dict(self) -> Dict[str, int]:
        return {
            "lines": self.lines,
            "words": self.words,
            "chars": self.chars,
            "chars_no_spaces": self.chars_no_spaces,
            "unique_words": self.unique_words,
        }


def text_stats(text: str) -> TextStats:
    words = text.split()
    return TextStats(
        lines=len(text.splitlines()),
        words=len(words),
        chars=len(text),
        chars_no_spaces=sum(1 for c in text if not c.isspace()),
        unique_words=len({w.lower() for w in words}),
    )
