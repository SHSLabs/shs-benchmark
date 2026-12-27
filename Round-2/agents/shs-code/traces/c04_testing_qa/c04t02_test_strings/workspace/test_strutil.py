"""Tests for strutil.py — covers every public function: shout, whisper, repeat."""

import pytest

from strutil import repeat, shout, whisper


# ---------------------------------------------------------------- shout ----

class TestShout:
    def test_basic(self):
        assert shout("hello") == "HELLO!"

    def test_already_uppercase(self):
        assert shout("HELLO") == "HELLO!"

    def test_mixed_case_with_digits_and_punctuation(self):
        assert shout("Hello, World! 42") == "HELLO, WORLD! 42!"

    def test_empty_string(self):
        assert shout("") == "!"

    def test_whitespace_only(self):
        assert shout("   ") == "   !"

    def test_unicode(self):
        assert shout("straße") == "STRASSE!"  # German sharp s uppercases to SS
        assert shout("café") == "CAFÉ!"

    def test_newlines_preserved(self):
        assert shout("a\nb") == "A\nB!"

    def test_returns_new_string(self):
        s = "hello"
        result = shout(s)
        assert result is not s
        assert s == "hello"  # input unchanged


# ------------------------------------------------------------- whisper ----

class TestWhisper:
    def test_basic(self):
        assert whisper("HELLO") == "hello"

    def test_already_lowercase(self):
        assert whisper("hello") == "hello"

    def test_mixed_case_with_digits_and_punctuation(self):
        assert whisper("Hello, World! 42") == "hello, world! 42"

    def test_empty_string(self):
        assert whisper("") == ""

    def test_whitespace_only(self):
        assert whisper("   ") == "   "

    def test_unicode(self):
        assert whisper("CAFÉ") == "café"

    def test_newlines_preserved(self):
        assert whisper("A\nB") == "a\nb"

    def test_returns_new_string(self):
        s = "HELLO"
        result = whisper(s)
        assert result is not s
        assert s == "HELLO"  # input unchanged


# -------------------------------------------------------------- repeat ----

class TestRepeat:
    def test_basic(self):
        assert repeat("ab", 3) == "ababab"

    def test_single(self):
        assert repeat("x", 1) == "x"

    def test_zero_repeats(self):
        assert repeat("hello", 0) == ""

    def test_empty_string(self):
        assert repeat("", 5) == ""
        assert repeat("", 0) == ""

    def test_negative_n_yields_empty_string(self):
        # Python semantics: s * n == "" for n < 0
        assert repeat("hello", -1) == ""
        assert repeat("hello", -100) == ""

    def test_large_n(self):
        assert repeat("a", 1000) == "a" * 1000
        assert len(repeat("ab", 10_000)) == 20_000

    def test_unicode(self):
        assert repeat("é", 3) == "ééé"

    def test_whitespace(self):
        assert repeat(" ", 3) == "   "

    def test_returns_new_string(self):
        s = "ab"
        result = repeat(s, 2)
        assert result is not s
        assert s == "ab"  # input unchanged


# --------------------------------------------------- cross-function props ----

class TestComposition:
    def test_shout_of_whisper_is_idempotent(self):
        assert shout(whisper("HeLLo")) == shout("hello")

    def test_repeat_then_shout(self):
        assert repeat(shout("hi"), 2) == "HI!HI!"

    def test_shout_then_repeat(self):
        assert shout(repeat("hi", 2)) == "HIHI!"