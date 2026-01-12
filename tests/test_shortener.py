"""Tests for PathShortener core functionality."""

import os
import pytest
from path_shorten.shortener import PathShortener, AbbreviationStrategy


class TestPathShortener:
    """Test PathShortener class."""

    def test_empty_path(self):
        shortener = PathShortener()
        assert shortener.shorten("") == ""

    def test_short_path_unchanged(self):
        shortener = PathShortener(max_length=50)
        path = "/home/user"
        assert shortener.shorten(path) == path

    def test_tilde_substitution(self):
        shortener = PathShortener(use_tilde=True)
        home = os.path.expanduser("~")
        path = os.path.join(home, "projects", "myapp")
        result = shortener.shorten(path)
        assert result.startswith("~")
        assert "projects" in result

    def test_no_tilde_substitution(self):
        shortener = PathShortener(use_tilde=False)
        home = os.path.expanduser("~")
        path = os.path.join(home, "projects")
        result = shortener.shorten(path)
        assert not result.startswith("~")

    def test_first_letter_strategy(self):
        shortener = PathShortener(
            strategy=AbbreviationStrategy.FIRST_LETTER,
            keep_leading=1,
            keep_trailing=1
        )
        path = "/home/user/projects/myapp/src"
        result = shortener.shorten(path)
        assert result == "/home/u/p/m/src"

    def test_vowel_removal_strategy(self):
        shortener = PathShortener(
            strategy=AbbreviationStrategy.VOWEL_REMOVAL,
            keep_leading=1,
            keep_trailing=1
        )
        path = "/home/user/projects/myapp/src"
        result = shortener.shorten(path)
        assert "sr" in result or "prjcts" in result

    def test_smart_strategy(self):
        shortener = PathShortener(
            strategy=AbbreviationStrategy.SMART,
            keep_leading=1,
            keep_trailing=1
        )
        path = "/home/user/projects/myapp/src"
        result = shortener.shorten(path)
        assert len(result) < len(path)

    def test_keep_leading_trailing(self):
        shortener = PathShortener(keep_leading=2, keep_trailing=2)
        path = "/home/user/projects/myapp/src/components"
        result = shortener.shorten(path)
        parts = result.split(os.sep)
        assert parts[0] == ""
        assert parts[1] == "home"
        assert parts[2] == "user"
        assert parts[-1] == "components"
        assert parts[-2] == "src"

    def test_hidden_files_preserved(self):
        shortener = PathShortener(keep_leading=1, keep_trailing=1)
        path = "/home/user/.config/app/settings"
        result = shortener.shorten(path)
        assert ".config" in result or ".c" in result

    def test_single_char_dirs(self):
        shortener = PathShortener(keep_leading=1, keep_trailing=1)
        path = "/a/b/c/d/e"
        result = shortener.shorten(path)
        assert result == "/a/b/c/d/e"

    def test_max_length_truncation(self):
        shortener = PathShortener(max_length=20, keep_leading=1, keep_trailing=1)
        path = "/home/user/very/long/path/to/file.txt"
        result = shortener.shorten(path)
        assert len(result) <= 20

    def test_relative_path(self):
        shortener = PathShortener(keep_leading=1, keep_trailing=1)
        path = "./projects/myapp/src"
        result = shortener.shorten(path)
        assert "projects" in result or "p" in result

    def test_path_with_extension(self):
        shortener = PathShortener(keep_leading=1, keep_trailing=1)
        path = "/home/user/projects/myapp/index.html"
        result = shortener.shorten(path)
        assert result.endswith("index.html")

    def test_short_path_no_abbreviation(self):
        shortener = PathShortener(keep_leading=2, keep_trailing=2)
        path = "/home/user/file.txt"
        result = shortener.shorten(path)
        assert result == path


class TestAbbreviationMethods:
    """Test internal abbreviation methods."""

    def test_split_path_absolute(self):
        shortener = PathShortener()
        parts = shortener._split_path("/home/user/projects")
        assert parts == ["home", "user", "projects"]

    def test_split_path_tilde(self):
        shortener = PathShortener()
        parts = shortener._split_path("~/projects/myapp")
        assert parts[0] == "~"
        assert "projects" in parts

    def test_abbreviate_first_letter(self):
        shortener = PathShortener(strategy=AbbreviationStrategy.FIRST_LETTER)
        assert shortener._abbreviate("projects") == "p"
        assert shortener._abbreviate("a") == "a"
        assert shortener._abbreviate(".hidden") == ".hidden"

    def test_remove_vowels(self):
        shortener = PathShortener()
        assert shortener._remove_vowels("projects") == "prjcts"
        assert shortener._remove_vowels("aaa") == "a"
        assert shortener._remove_vowels("xyz") == "xyz"

    def test_smart_abbreviate(self):
        shortener = PathShortener()
        result = shortener._smart_abbreviate("projects")
        assert len(result) < len("projects")
        assert shortener._smart_abbreviate("ab") == "ab"
