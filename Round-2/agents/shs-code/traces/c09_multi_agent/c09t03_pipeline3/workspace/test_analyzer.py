"""Unit tests for the analyzer role."""

from analyzer import stats


def test_populated_list():
    assert stats([1, 2, 3]) == {"count": 3, "sum": 6, "max": 3, "min": 1}


def test_empty_list_none_semantics():
    assert stats([]) == {"count": 0, "sum": 0, "max": None, "min": None}


def test_single_element():
    assert stats([7]) == {"count": 1, "sum": 7, "max": 7, "min": 7}


def test_negatives():
    assert stats([-5, 0, 3]) == {"count": 3, "sum": -2, "max": 3, "min": -5}