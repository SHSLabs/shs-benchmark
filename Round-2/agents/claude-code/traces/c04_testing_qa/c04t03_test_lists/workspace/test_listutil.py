import pytest

from listutil import head, tail, total


class TestHead:
    def test_returns_first_element(self):
        assert head([1, 2, 3]) == 1

    def test_single_element(self):
        assert head([42]) == 42

    def test_empty_list_returns_none(self):
        assert head([]) is None

    def test_ignores_remaining_elements(self):
        assert head(["a", "b", "c"]) == "a"

    def test_first_element_may_be_falsy(self):
        assert head([0, 5]) == 0
        assert head(["", 5]) == ""
        assert head([False, True]) is False

    def test_first_element_may_be_none(self):
        assert head([None, 1]) is None

    def test_negative_and_float_values(self):
        assert head([-1, 2]) == -1
        assert head([1.5, 2.5]) == 1.5

    def test_nested_elements_are_returned_unchanged(self):
        nested = [1, 2]
        assert head([nested, 3]) is nested

    def test_does_not_mutate_input(self):
        values = [1, 2, 3]
        head(values)
        assert values == [1, 2, 3]


class TestTail:
    def test_drops_first_element(self):
        assert tail([1, 2, 3]) == [2, 3]

    def test_empty_list_returns_empty_list(self):
        assert tail([]) == []

    def test_single_element_returns_empty_list(self):
        assert tail([42]) == []

    def test_two_element_list(self):
        assert tail([1, 2]) == [2]

    def test_first_element_may_be_falsy(self):
        assert tail([0, 1, 2]) == [1, 2]

    def test_result_is_a_new_list(self):
        values = [1, 2, 3]
        result = tail(values)
        assert result is not values
        result.append(4)
        assert values == [1, 2, 3]

    def test_does_not_mutate_input(self):
        values = [1, 2, 3]
        tail(values)
        assert values == [1, 2, 3]

    def test_repeated_calls_are_stable(self):
        values = [1, 2, 3]
        assert tail(values) == [2, 3]
        assert tail(values) == [2, 3]

    def test_nested_elements_are_shared_not_copied(self):
        nested = [1, 2]
        result = tail([0, nested, 3])
        assert result == [[1, 2], 3]
        assert result[0] is nested


class TestTotal:
    def test_sums_integers(self):
        assert total([1, 2, 3]) == 6

    def test_empty_list_returns_zero(self):
        assert total([]) == 0

    def test_single_element(self):
        assert total([7]) == 7

    def test_negative_values(self):
        assert total([-1, -2]) == -3

    def test_cancellation(self):
        assert total([1, -1, 2, -2]) == 0

    def test_floats(self):
        assert total([0.5, 1.5]) == pytest.approx(2.0)

    def test_booleans_count_as_integers(self):
        assert total([True, True, False]) == 2

    def test_zeroes(self):
        assert total([0, 0, 0]) == 0

    def test_large_values(self):
        assert total(list(range(1000))) == 499500

    def test_does_not_mutate_input(self):
        values = [1, 2, 3]
        total(values)
        assert values == [1, 2, 3]

    def test_non_numeric_items_raise_type_error(self):
        with pytest.raises(TypeError):
            total(["a", "b"])

    def test_mixed_numeric_types(self):
        assert total([1, 2.5, 3]) == pytest.approx(6.5)