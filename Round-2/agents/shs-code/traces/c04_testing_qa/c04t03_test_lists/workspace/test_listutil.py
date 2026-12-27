"""Tests for listutil.py — covers every public function (head, tail, total)."""

import pytest

from listutil import head, tail, total


# ---------------------------------------------------------------------------
# head
# ---------------------------------------------------------------------------
class TestHead:
    def test_returns_first_element(self):
        assert head([1, 2, 3]) == 1

    def test_single_element_list(self):
        assert head([42]) == 42

    def test_empty_list_returns_none(self):
        assert head([]) is None

    def test_first_element_can_be_falsy(self):
        assert head([0, 5]) == 0
        assert head(["", "a"]) == ""

    def test_does_not_mutate_input(self):
        data = [1, 2, 3]
        head(data)
        assert data == [1, 2, 3]

    def test_negative_and_mixed_types(self):
        assert head([-1, 2]) == -1
        assert head(["x", 1]) == "x"


# ---------------------------------------------------------------------------
# tail
# ---------------------------------------------------------------------------
class TestTail:
    def test_returns_all_but_first(self):
        assert tail([1, 2, 3]) == [2, 3]

    def test_single_element_returns_empty_list(self):
        assert tail([42]) == []

    def test_empty_list_returns_empty_list(self):
        assert tail([]) == []

    def test_two_element_list(self):
        assert tail([1, 2]) == [2]

    def test_does_not_mutate_input(self):
        data = [1, 2, 3]
        tail(data)
        assert data == [1, 2, 3]

    def test_result_is_a_new_list(self):
        data = [1, 2, 3]
        result = tail(data)
        assert result is not data


# ---------------------------------------------------------------------------
# total
# ---------------------------------------------------------------------------
class TestTotal:
    def test_sums_positive_integers(self):
        assert total([1, 2, 3]) == 6

    def test_empty_list_returns_zero(self):
        assert total([]) == 0

    def test_single_element(self):
        assert total([7]) == 7

    def test_negative_numbers(self):
        assert total([-1, -2, 3]) == 0

    def test_floats(self):
        assert total([1.5, 2.5]) == pytest.approx(4.0)

    def test_does_not_mutate_input(self):
        data = [1, 2, 3]
        total(data)
        assert data == [1, 2, 3]


# ---------------------------------------------------------------------------
# Cross-function invariants
# ---------------------------------------------------------------------------
class TestInvariants:
    def test_total_equals_head_plus_total_of_tail(self):
        data = [3, 1, 4, 1, 5]
        assert total(data) == head(data) + total(tail(data))

    def test_head_and_tail_partition(self):
        data = [1, 2, 3, 4]
        assert [head(data)] + tail(data) == data