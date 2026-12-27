"""Tests for calc.py — covers add, sub, mul, div including edge cases."""

import pytest

from calc import add, sub, mul, div


# ---------- add ----------

class TestAdd:
    def test_positive_integers(self):
        assert add(2, 3) == 5

    def test_negative_integers(self):
        assert add(-2, -3) == -5

    def test_mixed_signs(self):
        assert add(-2, 3) == 1

    def test_identity_zero(self):
        assert add(0, 0) == 0
        assert add(7, 0) == 7
        assert add(0, 7) == 7

    def test_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_large_numbers(self):
        assert add(10**18, 10**18) == 2 * 10**18

    def test_commutative(self):
        assert add(4, 9) == add(9, 4)


# ---------- sub ----------

class TestSub:
    def test_positive_integers(self):
        assert sub(5, 3) == 2

    def test_negative_result(self):
        assert sub(3, 5) == -2

    def test_negative_operands(self):
        assert sub(-2, -3) == 1

    def test_identity_zero(self):
        assert sub(7, 0) == 7
        assert sub(0, 7) == -7
        assert sub(0, 0) == 0

    def test_floats(self):
        assert sub(0.3, 0.1) == pytest.approx(0.2)

    def test_not_commutative(self):
        assert sub(4, 9) != sub(9, 4)


# ---------- mul ----------

class TestMul:
    def test_positive_integers(self):
        assert mul(3, 4) == 12

    def test_by_zero(self):
        assert mul(0, 5) == 0
        assert mul(5, 0) == 0
        assert mul(0, 0) == 0

    def test_negative_times_positive(self):
        assert mul(-3, 4) == -12

    def test_negative_times_negative(self):
        assert mul(-3, -4) == 12

    def test_floats(self):
        assert mul(2.5, 4) == pytest.approx(10.0)

    def test_commutative(self):
        assert mul(6, 7) == mul(7, 6)


# ---------- div ----------

class TestDiv:
    def test_exact_division(self):
        assert div(10, 2) == 5

    def test_fractional_result(self):
        assert div(1, 2) == 0.5

    def test_negative_operands(self):
        assert div(-10, 2) == -5
        assert div(10, -2) == -5
        assert div(-10, -2) == 5

    def test_zero_numerator(self):
        assert div(0, 5) == 0

    def test_divide_by_one(self):
        assert div(7, 1) == 7

    def test_floats(self):
        assert div(0.3, 0.1) == pytest.approx(3.0)

    def test_divide_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError):
            div(1, 0)

    def test_zero_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError):
            div(0, 0)

    def test_negative_divide_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError):
            div(-5, 0)