import pytest

from rangeset import RangeSet


def test_basic_add_contains():
    rs = RangeSet()
    rs.add(1, 5)
    assert rs.contains(1)
    assert rs.contains(3)
    assert rs.contains(5)
    assert not rs.contains(0)
    assert not rs.contains(6)


def test_size_empty():
    assert RangeSet().size() == 0
    assert len(RangeSet()) == 0


def test_size_single_point():
    rs = RangeSet()
    rs.add(7, 7)
    assert rs.size() == 1
    assert rs.contains(7)


def test_size_overlap_counted_once():
    rs = RangeSet()
    rs.add(1, 10)
    rs.add(5, 15)
    assert rs.size() == 15
    assert rs._r == [(1, 15)]


def test_adjacent_ranges_merge():
    rs = RangeSet()
    rs.add(1, 3)
    rs.add(4, 6)
    assert rs._r == [(1, 6)]
    assert rs.size() == 6


def test_out_of_order_adds_merge():
    rs = RangeSet()
    rs.add(5, 6)
    rs.add(1, 2)
    rs.add(3, 4)
    assert rs._r == [(1, 6)]
    assert rs.size() == 6


def test_duplicate_add_is_idempotent():
    rs = RangeSet()
    rs.add(2, 8)
    rs.add(2, 8)
    assert rs._r == [(2, 8)]
    assert rs.size() == 7


def test_negative_bounds():
    rs = RangeSet()
    rs.add(-3, -1)
    rs.add(0, 0)
    assert rs._r == [(-3, 0)]
    assert rs.size() == 4
    assert rs.contains(-2)
    assert rs.contains(0)
    assert not rs.contains(1)


def test_disjoint_ranges_not_merged():
    rs = RangeSet()
    rs.add(1, 2)
    rs.add(4, 5)
    assert rs._r == [(1, 2), (4, 5)]
    assert rs.size() == 4
    assert not rs.contains(3)


def test_invalid_range_raises():
    with pytest.raises(ValueError):
        RangeSet().add(5, 4)