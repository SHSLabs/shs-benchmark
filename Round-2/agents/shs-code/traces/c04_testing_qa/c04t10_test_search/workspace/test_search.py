"""Tests for search.py — covers every public function: find_first, count_occ.

Edge cases included: empty containers, missing elements, duplicates,
first-vs-last occurrence, non-list iterables, and equality-based matching.
"""

import pytest

from search import find_first, count_occ


# ---------------------------------------------------------------------------
# find_first
# ---------------------------------------------------------------------------

class TestFindFirst:
    def test_finds_element_at_start(self):
        assert find_first([1, 2, 3], 1) == 0

    def test_finds_element_in_middle(self):
        assert find_first([1, 2, 3], 2) == 1

    def test_finds_element_at_end(self):
        assert find_first([1, 2, 3], 3) == 2

    def test_returns_first_occurrence_with_duplicates(self):
        assert find_first([5, 1, 5, 5], 5) == 0

    def test_missing_element_returns_minus_one(self):
        assert find_first([1, 2, 3], 99) == -1

    def test_empty_list_returns_minus_one(self):
        assert find_first([], 1) == -1

    def test_single_element_list_found(self):
        assert find_first(["a"], "a") == 0

    def test_single_element_list_not_found(self):
        assert find_first(["a"], "b") == -1

    def test_works_with_strings(self):
        assert find_first(["apple", "banana", "cherry"], "banana") == 1

    def test_works_with_tuples(self):
        assert find_first((10, 20, 30), 20) == 1

    def test_works_with_empty_tuple(self):
        assert find_first((), 1) == -1

    def test_works_with_generators(self):
        # enumerate() consumes any iterable, not just lists
        assert find_first((x for x in [4, 5, 6]), 6) == 2

    def test_mixed_types(self):
        assert find_first([1, "two", 3.0, None], None) == 3

    def test_equality_based_matching(self):
        # 1 == True and 1 == 1.0 in Python; find_first uses ==, not identity
        assert find_first([0, 1, 2], True) == 1
        assert find_first([0, 1, 2], 1.0) == 1

    def test_negative_numbers(self):
        assert find_first([-3, -2, -1], -2) == 1

    def test_does_not_mutate_input(self):
        data = [3, 1, 2]
        find_first(data, 2)
        assert data == [3, 1, 2]


# ---------------------------------------------------------------------------
# count_occ
# ---------------------------------------------------------------------------

class TestCountOcc:
    def test_counts_single_occurrence(self):
        assert count_occ([1, 2, 3], 2) == 1

    def test_counts_multiple_occurrences(self):
        assert count_occ([1, 2, 2, 2, 3], 2) == 3

    def test_element_absent_returns_zero(self):
        assert count_occ([1, 2, 3], 99) == 0

    def test_empty_list_returns_zero(self):
        assert count_occ([], 1) == 0

    def test_all_elements_match(self):
        assert count_occ([7, 7, 7], 7) == 3

    def test_works_with_strings(self):
        assert count_occ(["a", "b", "a", "c", "a"], "a") == 3

    def test_works_with_tuples(self):
        assert count_occ((1, 2, 1), 1) == 2

    def test_mixed_types(self):
        assert count_occ([1, "1", True, None, None], None) == 2

    def test_equality_based_matching(self):
        # list.count uses ==, so 1 matches True and 1.0
        assert count_occ([1, True, 1.0, 2], 1) == 3

    def test_negative_numbers(self):
        assert count_occ([-1, -1, 0, 1], -1) == 2

    def test_does_not_mutate_input(self):
        data = [1, 1, 2]
        count_occ(data, 1)
        assert data == [1, 1, 2]


# ---------------------------------------------------------------------------
# Parametrized sanity sweep
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "data,target,expected",
    [
        ([], "x", -1),
        ([1], 1, 0),
        ([2, 2], 2, 0),
        ([1, 2, 3], 4, -1),
    ],
)
def test_find_first_parametrized(data, target, expected):
    assert find_first(data, target) == expected


@pytest.mark.parametrize(
    "data,target,expected",
    [
        ([], "x", 0),
        ([1], 1, 1),
        ([2, 2], 2, 2),
        ([1, 2, 3], 4, 0),
    ],
)
def test_count_occ_parametrized(data, target, expected):
    assert count_occ(data, target) == expected