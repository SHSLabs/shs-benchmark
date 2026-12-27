"""Unit + integration tests for the parse -> stats -> report pipeline."""

from parser import parse
from analyzer import stats
from reporter import format_stats
from main import run


# --- parser ---
def test_parser_empty():
    assert parse("") == []
    assert parse("   ") == []


def test_parser_separators():
    assert parse("1, 2, 3") == [1, 2, 3]
    assert parse("4 5 6") == [4, 5, 6]
    assert parse("1,2 3,  4") == [1, 2, 3, 4]


def test_parser_negatives():
    assert parse("-3, 7, -1") == [-3, 7, -1]


# --- analyzer ---
def test_stats_empty():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}


def test_stats_single():
    assert stats([-4]) == {"count": 1, "sum": -4, "max": -4, "min": -4}


def test_stats_multi():
    assert stats([2, 5, 1]) == {"count": 3, "sum": 8, "max": 5, "min": 1}


# --- reporter ---
def test_reporter_populated():
    s = {"count": 3, "sum": 8, "max": 5, "min": 1}
    assert format_stats(s) == "count=3 sum=8 max=5 min=1"


def test_reporter_empty():
    s = {"count": 0, "sum": 0, "max": None, "min": None}
    assert format_stats(s) == "count=0 sum=0 max=None min=None"


# --- integration ---
def test_run_comma():
    assert run("1, 2, 3, 4, 5") == "count=5 sum=15 max=5 min=1"


def test_run_space():
    assert run("10 20") == "count=2 sum=30 max=20 min=10"


def test_run_mixed():
    assert run("3, 1 4, 5") == "count=4 sum=13 max=5 min=1"


def test_run_empty():
    assert run("") == "count=0 sum=0 max=None min=None"


if __name__ == "__main__":
    import sys

    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as e:
                failures += 1
                print(f"FAIL {name}: {e}")
    sys.exit(1 if failures else 0)