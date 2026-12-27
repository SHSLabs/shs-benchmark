"""Unit + integration tests for the parse -> stats -> report pipeline."""

import pytest

from analyzer import stats
from main import run
from parser import parse
from reporter import format_stats


# --- parser ---

def test_parse_empty():
    assert parse("") == []
    assert parse("   ") == []
    assert parse(None) == []


def test_parse_comma_only():
    assert parse("1,2,3") == [1, 2, 3]


def test_parse_space_only():
    assert parse("1 2 3") == [1, 2, 3]


def test_parse_mixed_separators():
    assert parse("1, 2 3,4") == [1, 2, 3, 4]
    assert parse("1,,2   ,  3") == [1, 2, 3]


def test_parse_negatives_and_single():
    assert parse("-5, 10") == [-5, 10]
    assert parse("7") == [7]


def test_parse_invalid_token():
    with pytest.raises(ValueError):
        parse("1, x")


# --- analyzer ---

def test_stats_empty():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}


def test_stats_single():
    assert stats([5]) == {"count": 1, "sum": 5, "max": 5, "min": 5}


def test_stats_multi():
    assert stats([3, 1, 2]) == {"count": 3, "sum": 6, "max": 3, "min": 1}
    assert stats([-2, -10]) == {"count": 2, "sum": -12, "max": -2, "min": -10}


# --- reporter ---

def test_format_stats_populated():
    s = {"count": 3, "sum": 6, "max": 3, "min": 1}
    assert format_stats(s) == "count=3 sum=6 max=3 min=1"


def test_format_stats_empty():
    s = {"count": 0, "sum": 0, "max": None, "min": None}
    assert format_stats(s) == "count=0 sum=0 max=None min=None"


# --- end-to-end ---

def test_run_populated():
    assert run("1, 2 3,4") == "count=4 sum=10 max=4 min=1"


def test_run_empty():
    assert run("") == "count=0 sum=0 max=None min=None"