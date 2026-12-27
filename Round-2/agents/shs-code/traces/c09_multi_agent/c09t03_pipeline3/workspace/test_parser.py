"""Unit tests for the parser role."""

from parser import parse


def test_comma_separated():
    assert parse("1, 2, 3") == [1, 2, 3]


def test_space_separated():
    assert parse("1 2 3") == [1, 2, 3]


def test_mixed_separators_and_whitespace():
    assert parse("1,2   3,  4 5") == [1, 2, 3, 4, 5]


def test_empty_string():
    assert parse("") == []


def test_whitespace_only():
    assert parse("   ") == []


def test_negative_numbers():
    assert parse("-5, 10, -3") == [-5, 10, -3]


def test_single_value():
    assert parse("42") == [42]