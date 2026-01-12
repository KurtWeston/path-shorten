"""Core path shortening logic."""

import os
from enum import Enum
from pathlib import Path
from typing import Optional


class AbbreviationStrategy(Enum):
    FIRST_LETTER = "first"
    VOWEL_REMOVAL = "vowel"
    SMART = "smart"


class PathShortener:
    def __init__(
        self,
        max_length: Optional[int] = None,
        strategy: AbbreviationStrategy = AbbreviationStrategy.FIRST_LETTER,
        keep_leading: int = 1,
        keep_trailing: int = 2,
        use_tilde: bool = True,
    ):
        self.max_length = max_length
        self.strategy = strategy
        self.keep_leading = keep_leading
        self.keep_trailing = keep_trailing
        self.use_tilde = use_tilde

    def shorten(self, path: str) -> str:
        if not path:
            return path

        original_path = path
        path = os.path.expanduser(path)
        path = os.path.normpath(path)

        if self.use_tilde:
            home = os.path.expanduser("~")
            if path.startswith(home):
                path = "~" + path[len(home):]

        if self.max_length and len(path) <= self.max_length:
            return path

        parts = self._split_path(path)
        if len(parts) <= self.keep_leading + self.keep_trailing:
            return path

        shortened = self._abbreviate_parts(parts)
        result = self._join_path(shortened, path.startswith("/"))

        if self.max_length and len(result) > self.max_length:
            result = self._truncate_middle(result)

        return result

    def _split_path(self, path: str) -> list[str]:
        if path.startswith("~"):
            parts = ["~"] + path[2:].split(os.sep) if len(path) > 1 else ["~"]
        else:
            parts = path.split(os.sep)
        return [p for p in parts if p]

    def _abbreviate_parts(self, parts: list[str]) -> list[str]:
        if len(parts) <= self.keep_leading + self.keep_trailing:
            return parts

        result = parts[:self.keep_leading]
        middle = parts[self.keep_leading:-self.keep_trailing] if self.keep_trailing > 0 else parts[self.keep_leading:]
        result.extend([self._abbreviate(p) for p in middle])
        if self.keep_trailing > 0:
            result.extend(parts[-self.keep_trailing:])
        return result

    def _abbreviate(self, segment: str) -> str:
        if len(segment) <= 1 or segment.startswith("."):
            return segment

        if self.strategy == AbbreviationStrategy.FIRST_LETTER:
            return segment[0]
        elif self.strategy == AbbreviationStrategy.VOWEL_REMOVAL:
            return self._remove_vowels(segment)
        else:
            return self._smart_abbreviate(segment)

    def _remove_vowels(self, segment: str) -> str:
        vowels = "aeiouAEIOU"
        result = "".join([c for c in segment if c not in vowels])
        return result if result else segment[0]

    def _smart_abbreviate(self, segment: str) -> str:
        if len(segment) <= 3:
            return segment
        consonants = self._remove_vowels(segment)
        return consonants[:2] if len(consonants) >= 2 else segment[0]

    def _join_path(self, parts: list[str], is_absolute: bool) -> str:
        if not parts:
            return "/" if is_absolute else "."
        if parts[0] == "~":
            return "~" + os.sep + os.sep.join(parts[1:]) if len(parts) > 1 else "~"
        result = os.sep.join(parts)
        return (os.sep + result) if is_absolute and not result.startswith(os.sep) else result

    def _truncate_middle(self, path: str) -> str:
        if len(path) <= self.max_length:
            return path
        ellipsis = "..."
        available = self.max_length - len(ellipsis)
        if available < 2:
            return path[:self.max_length]
        start_len = available // 2
        end_len = available - start_len
        return path[:start_len] + ellipsis + path[-end_len:]
