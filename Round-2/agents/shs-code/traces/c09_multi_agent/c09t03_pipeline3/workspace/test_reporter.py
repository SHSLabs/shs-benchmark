"""Unit tests for the reporter role."""

from reporter import format_stats


def test_exact_output_string():
    s = {"count": 3, "sum": 6, "max": 3, "min": 1}
    assert format_stats(s) == "count=3 sum=6 max=3 min=1"


def test_empty_stats_rendering():
    s = {"count": 0, "sum": 0, "max": None, "min": None}
    assert format_stats(s) == "count=0 sum=0 max=None min=None"


def test_negative_values():
    s = {"count": 3, "sum": -2, "max": 3, "min": -5}
    assert format_stats(s) == "count=3 sum=-2 max=3 min=-5"