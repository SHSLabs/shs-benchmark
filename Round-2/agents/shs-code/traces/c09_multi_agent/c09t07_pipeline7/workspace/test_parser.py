"""Unit tests for the parser role."""

from parser import parse


def test_empty_string():
    assert parse("") == []


def test_none_input():
    assert parse(None) == []


def test_spaces():
    assert parse("1 2 3") == [1, 2, 3]


def test_commas():
    assert parse("1,2,3") == [1, 2, 3]


def test_mixed_delimiters():
    assert parse("1,2 3, 4") == [1, 2, 3, 4]


def test_negatives():
    assert parse("-1, -2 3") == [-1, -2, 3]


def test_ignores_noise():
    assert parse("a 5, b-3, c") == [5, -3]
