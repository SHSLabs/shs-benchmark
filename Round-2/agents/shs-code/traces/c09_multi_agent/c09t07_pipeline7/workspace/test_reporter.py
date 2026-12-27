"""Unit tests for the reporter role."""

from reporter import format_stats


def test_populated_stats():
    s = {"count": 3, "sum": 6, "max": 3, "min": 1}
    assert format_stats(s) == "count=3 sum=6 max=3 min=1"


def test_empty_stats_none_rendering():
    s = {"count": 0, "sum": 0, "max": None, "min": None}
    assert format_stats(s) == "count=0 sum=0 max=None min=None"
