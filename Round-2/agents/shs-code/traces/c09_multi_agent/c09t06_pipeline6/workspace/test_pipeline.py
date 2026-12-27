"""Unit + end-to-end tests for the parse -> stats -> format_stats pipeline."""

from parser import parse
from analyzer import stats
from reporter import format_stats
from main import run


# --- parser ---

def test_parse_empty():
    assert parse("") == []
    assert parse("   ") == []


def test_parse_spaces():
    assert parse("4 5 6") == [4, 5, 6]


def test_parse_commas():
    assert parse("1, 2, 3") == [1, 2, 3]


def test_parse_mixed_separators():
    assert parse("1,2 3, 4") == [1, 2, 3, 4]


def test_parse_negatives():
    assert parse("-5, 10, 3") == [-5, 10, 3]


# --- analyzer ---

def test_stats_empty():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}


def test_stats_single():
    assert stats([7]) == {"count": 1, "sum": 7, "max": 7, "min": 7}


def test_stats_multi():
    assert stats([3, 1, 2]) == {"count": 3, "sum": 6, "max": 3, "min": 1}


# --- reporter ---

def test_format_stats_populated():
    s = {"count": 3, "sum": 6, "max": 3, "min": 1}
    assert format_stats(s) == "count=3 sum=6 max=3 min=1"


def test_format_stats_empty_none():
    s = {"count": 0, "sum": 0, "max": None, "min": None}
    assert format_stats(s) == "count=0 sum=0 max=None min=None"


# --- end-to-end ---

def test_run_sample():
    assert run("1, 2, 3, 4, 5") == "count=5 sum=15 max=5 min=1"


def test_run_empty():
    assert run("") == "count=0 sum=0 max=None min=None"