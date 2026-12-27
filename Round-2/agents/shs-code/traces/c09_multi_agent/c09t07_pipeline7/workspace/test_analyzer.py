"""Unit tests for the analyzer role."""

from analyzer import stats


def test_empty_list():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}


def test_single_value():
    assert stats([5]) == {"count": 1, "sum": 5, "max": 5, "min": 5}


def test_multi_value():
    assert stats([1, 2, 3]) == {"count": 3, "sum": 6, "max": 3, "min": 1}


def test_negatives():
    assert stats([-4, 0, 7]) == {"count": 3, "sum": 3, "max": 7, "min": -4}
