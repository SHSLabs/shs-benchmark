import math

import pytest

from geo import circle_area, rect_area, square_perimeter


class TestCircleArea:
    def test_unit_radius(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_integer_radius(self):
        assert circle_area(2) == pytest.approx(4 * math.pi)
        assert circle_area(3) == pytest.approx(9 * math.pi)
        assert circle_area(10) == pytest.approx(100 * math.pi)

    def test_fractional_radius(self):
        assert circle_area(0.5) == pytest.approx(math.pi * 0.25)
        assert circle_area(1.5) == pytest.approx(math.pi * 2.25)

    def test_zero_radius(self):
        assert circle_area(0) == 0.0

    def test_negative_radius_is_not_rejected(self):
        # Documented behaviour: the function squares r, so a negative radius
        # yields the same area as its absolute value.
        assert circle_area(-2) == pytest.approx(circle_area(2))

    def test_scales_with_square_of_radius(self):
        assert circle_area(2 * 3) == pytest.approx(9 * circle_area(2))

    def test_large_radius(self):
        assert circle_area(1e6) == pytest.approx(math.pi * 1e12, rel=1e-12)

    def test_returns_float(self):
        assert isinstance(circle_area(1), float)


class TestRectArea:
    def test_square_is_rectangle(self):
        assert rect_area(3, 3) == 9

    def test_integer_sides(self):
        assert rect_area(4, 5) == 20
        assert rect_area(1, 1) == 1

    def test_fractional_sides(self):
        assert rect_area(2.5, 4) == pytest.approx(10.0)
        assert rect_area(0.1, 0.2) == pytest.approx(0.02)

    def test_zero_side(self):
        assert rect_area(0, 5) == 0
        assert rect_area(5, 0) == 0
        assert rect_area(0, 0) == 0

    def test_negative_side(self):
        # Documented behaviour: no validation, so signs pass straight through.
        assert rect_area(-3, 4) == -12
        assert rect_area(-3, -4) == 12

    def test_commutative(self):
        assert rect_area(7, 11) == rect_area(11, 7)

    def test_large_sides(self):
        assert rect_area(1e6, 1e6) == pytest.approx(1e12)


class TestSquarePerimeter:
    def test_unit_side(self):
        assert square_perimeter(1) == 4

    def test_integer_sides(self):
        assert square_perimeter(2) == 8
        assert square_perimeter(5) == 20
        assert square_perimeter(100) == 400

    def test_fractional_side(self):
        assert square_perimeter(0.5) == pytest.approx(2.0)
        assert square_perimeter(2.25) == pytest.approx(9.0)

    def test_zero_side(self):
        assert square_perimeter(0) == 0

    def test_negative_side(self):
        # Documented behaviour: no validation, so signs pass straight through.
        assert square_perimeter(-3) == -12

    def test_is_four_times_side(self):
        for s in (1, 2, 3.5, 17):
            assert square_perimeter(s) == pytest.approx(4 * s)

    def test_large_side(self):
        assert square_perimeter(1e6) == pytest.approx(4e6)


class TestPublicApi:
    def test_all_three_functions_are_importable_and_callable(self):
        for func in (circle_area, rect_area, square_perimeter):
            assert callable(func)

    def test_arity(self):
        import inspect

        assert len(inspect.signature(circle_area).parameters) == 1
        assert len(inspect.signature(rect_area).parameters) == 2
        assert len(inspect.signature(square_perimeter).parameters) == 1