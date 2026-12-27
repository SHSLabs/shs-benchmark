"""End-to-end and unit tests for the parser -> analyzer -> reporter pipeline."""

from parser import parse
from analyzer import stats
from reporter import format_stats
from main import run


def test_parser():
    assert parse("") == []
    assert parse("   ") == []
    assert parse("1, 2, 3") == [1, 2, 3]
    assert parse("1 2 3") == [1, 2, 3]
    assert parse("1,2 3, 4") == [1, 2, 3, 4]
    assert parse("abc 5, -3, x7") == [5, -3, 7]


def test_analyzer():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}
    assert stats([4, 2, 9]) == {"count": 3, "sum": 15, "max": 9, "min": 2}
    assert stats([5]) == {"count": 1, "sum": 5, "max": 5, "min": 5}


def test_reporter():
    assert format_stats({"count": 3, "sum": 15, "max": 9, "min": 2}) == "count=3 sum=15 max=9 min=2"
    assert format_stats({"count": 0, "sum": 0, "max": None, "min": None}) == "count=0 sum=0 max=None min=None"


def test_run_end_to_end():
    assert run("1, 2, 3") == "count=3 sum=6 max=3 min=1"
    assert run("") == "count=0 sum=0 max=None min=None"
    assert run("10 20, 30") == "count=3 sum=60 max=30 min=10"


if __name__ == "__main__":
    test_parser()
    test_analyzer()
    test_reporter()
    test_run_end_to_end()
    print("ALL TESTS PASSED")
