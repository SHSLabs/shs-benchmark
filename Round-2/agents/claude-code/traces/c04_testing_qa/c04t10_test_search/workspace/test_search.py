import pytest

from search import count_occ, find_first


class TestFindFirst:
    @pytest.mark.parametrize(
        "seq, target, expected",
        [
            ([1, 2, 3], 1, 0),
            ([1, 2, 3], 2, 1),
            ([1, 2, 3], 3, 2),
            (["a", "b", "c"], "c", 2),
            (["a", "b", "c"], "a", 0),
            ([1, 2, 3], 4, -1),
            ([1, 2, 3], "4", -1),
            ([], 1, -1),
            ([], [], -1),
            ([1, 1, 1], 1, 0),
            ([1, 1, 2, 1], 1, 0),
            ([1, 2, 1, 2], 2, 1),
            ([5], 5, 0),
            ([5], 6, -1),
            (list(range(1000)), 999, 999),
            (list(range(1000)), 1000, -1),
        ],
    )
    def test_returns_index_or_minus_one(self, seq, target, expected):
        assert find_first(seq, target) == expected

    def test_accepts_tuple(self):
        assert find_first((1, 2, 3), 2) == 1

    def test_accepts_string(self):
        assert find_first("hello", "l") == 2
        assert find_first("hello", "z") == -1

    def test_accepts_generator(self):
        assert find_first(iter([1, 2, 3]), 3) == 2

    def test_stops_at_first_match(self):
        consumed = []

        def source():
            for value in (1, 2, 3, 4):
                consumed.append(value)
                yield value

        assert find_first(source(), 2) == 1
        assert consumed == [1, 2]

    def test_does_not_mutate_input(self):
        seq = [3, 1, 2]
        find_first(seq, 1)
        assert seq == [3, 1, 2]

    def test_equality_not_identity(self):
        assert find_first([1.5, 2.5], 1.5) == 0
        assert find_first([True, False], 1) == 0
        assert find_first([False, True], 1) == 1

    def test_none_target(self):
        assert find_first([1, None, 2], None) == 1
        assert find_first([1, 2], None) == -1

    def test_unorderable_elements(self):
        first, second = object(), object()
        assert find_first([first, second], first) == 0
        assert find_first([first, second], second) == 1

    def test_non_list_iterable(self):
        class Sequence:
            def __init__(self, items):
                self.items = items

            def __iter__(self):
                return iter(self.items)

            def __len__(self):
                return len(self.items)

        assert find_first(Sequence([1, 2, 3]), 3) == 2

    def test_iterates_dict_keys(self):
        assert find_first({1: "a", 2: "b"}, 2) == 1
        assert find_first({1: "a", 2: "b"}, "a") == -1

    def test_rejects_non_iterable(self):
        with pytest.raises(TypeError):
            find_first(5, 5)


class TestCountOcc:
    @pytest.mark.parametrize(
        "seq, target, expected",
        [
            ([1, 2, 3], 1, 1),
            ([1, 2, 3], 4, 0),
            ([], 1, 0),
            ([], [], 0),
            ([1, 1, 1], 1, 3),
            ([1, 1, 1], 2, 0),
            ([1, 2, 1, 2, 1], 1, 3),
            ([1, 2, 1, 2, 1], 2, 2),
            ([5], 5, 1),
            ([5], 6, 0),
            (["a", "b", "a"], "a", 2),
            ([None, None, 1], None, 2),
            ([1, 1.0, True], 1, 3),
            ([1, 1.0, True], 2, 0),
            (list(range(1000)), 500, 1),
            (list(range(1000)), 1000, 0),
        ],
    )
    def test_counts_occurrences(self, seq, target, expected):
        assert count_occ(seq, target) == expected

    def test_accepts_tuple(self):
        assert count_occ((1, 2, 1), 1) == 2

    def test_accepts_string(self):
        assert count_occ("banana", "a") == 3
        assert count_occ("banana", "z") == 0

    def test_does_not_mutate_input(self):
        seq = [1, 1, 2]
        count_occ(seq, 1)
        assert seq == [1, 1, 2]

    def test_equality_not_identity(self):
        assert count_occ([1.5, 1.5], 1.5) == 2

    def test_unorderable_elements(self):
        sentinel = object()
        assert count_occ([sentinel, sentinel], sentinel) == 2

    @pytest.mark.parametrize(
        "seq",
        [
            pytest.param(iter([1, 1, 2]), id="iterator"),
            pytest.param(5, id="int"),
            pytest.param(None, id="none"),
            pytest.param({1: "a", 2: "b"}, id="dict"),
        ],
    )
    def test_requires_container_with_count(self, seq):
        with pytest.raises(AttributeError):
            count_occ(seq, 1)