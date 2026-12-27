"""Tests for geo.py — covers circle_area, rect_area, square_perimeter."""
import math

import pytest

from geo import circle_area, rect_area, square_perimeter


# ---------------------------------------------------------------- circle_area

class TestCircleArea:
    def test_unit_radius(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_radius_two(self):
        assert circle_area(2) == pytest.approx(4 * math.pi)

    def test_fractional_radius(self):
        assert circle_area(0.5) == pytest.approx(math.pi * 0.25)

    def test_zero_radius(self):
        assert circle_area(0) == 0.0

    def test_negative_radius_returns_positive(self):
        # Implementation squares r, so negatives yield the same area as positives.
        assert circle_area(-3) == pytest.approx(circle_area(3))

    def test_large_radius(self):
        assert circle_area(1e6) == pytest.approx(math.pi * 1e12)

    def test_result_is_float(self):
        assert isinstance(circle_area(2), float)


# ------------------------------------------------------------------ rect_area

class TestRectArea:
    def test_square_shape(self):
        assert rect_area(3, 3) == 9

    def test_typical_rectangle(self):
        assert rect_area(4, 5) == 20

    def test_commutative(self):
        assert rect_area(2, 7) == rect_area(7, 2)

    def test_fractional_sides(self):
        assert rect_area(1.5, 2.0) == pytest.approx(3.0)

    def test_zero_width(self):
        assert rect_area(0, 10) == 0

    def test_zero_height(self):
        assert rect_area(10, 0) == 0

    def test_both_zero(self):
        assert rect_area(0, 0) == 0

    def test_negative_sides(self):
        # Plain multiplication: two negatives give a positive product.
        assert rect_area(-2, -3) == 6
        assert rect_area(-2, 3) == -6


# ---------------------------------------------------------- square_perimeter

class TestSquarePerimeter:
    def test_side_one(self):
        assert square_perimeter(1) == 4

    def test_typical_side(self):
        assert square_perimeter(5) == 20

    def test_fractional_side(self):
        assert square_perimeter(2.5) == pytest.approx(10.0)

    def test_zero_side(self):
        assert square_perimeter(0) == 0

    def test_negative_side(self):
        assert square_perimeter(-4) == -16

    def test_large_side(self):
        assert square_perimeter(10**9) == 4 * 10**9


# ------------------------------------------------------------- parametrized

@pytest.mark.parametrize(
    "r,expected",
    [(0, 0.0), (1, math.pi), (2, 4 * math.pi), (10, 100 * math.pi)],
)
def test_circle_area_parametrized(r, expected):
    assert circle_area(r) == pytest.approx(expected)


@pytest.mark.parametrize(
    "w,h,expected",
    [(0, 5, 0), (5, 0, 0), (3, 4, 12), (0.5, 0.5, 0.25)],
)
def test_rect_area_parametrized(w, h, expected):
    assert rect_area(w, h) == pytest.approx(expected)


@pytest.mark.parametrize(
    "s,expected",
    [(0, 0), (1, 4), (7, 28), (0.25, 1.0)],
)
def test_square_perimeter_parametrized(s, expected):
    assert square_perimeter(s) == pytest.approx(expected)