"""Tests for pricing.py — covers with_tax and discount, incl. edge cases."""

import pytest

from pricing import with_tax, discount


# ---------------------------------------------------------------------------
# with_tax
# ---------------------------------------------------------------------------

class TestWithTax:
    def test_default_rate_is_10_percent(self):
        assert with_tax(100) == 110.0

    def test_explicit_rate(self):
        assert with_tax(100, 0.05) == 105.0

    def test_zero_rate_returns_price_unchanged(self):
        assert with_tax(49.99, 0) == 49.99

    def test_zero_price(self):
        assert with_tax(0) == 0.0

    def test_result_rounded_to_two_decimals(self):
        # 19.99 * 1.07 = 21.3893 -> 21.39
        assert with_tax(19.99, 0.07) == 21.39

    def test_negative_price(self):
        assert with_tax(-100, 0.1) == -110.0

    def test_negative_rate(self):
        # "tax" with a negative rate acts as a reduction
        assert with_tax(100, -0.5) == 50.0

    def test_large_rate(self):
        assert with_tax(100, 1.0) == 200.0  # 100% tax doubles the price

    def test_float_precision_rounding(self):
        # 0.1 + 1 == 1.1 exactly representable issues avoided by round()
        assert with_tax(1.005, 0) == 1.0  # round(1.005, 2) -> 1.0 (banker's rounding)

    def test_returns_float(self):
        assert isinstance(with_tax(10), float)


# ---------------------------------------------------------------------------
# discount
# ---------------------------------------------------------------------------

class TestDiscount:
    def test_simple_percentage(self):
        assert discount(100, 10) == 90.0

    def test_zero_percent_discount(self):
        assert discount(55.5, 0) == 55.5

    def test_full_discount_is_zero(self):
        assert discount(80, 100) == 0.0

    def test_over_100_percent_gives_negative(self):
        # No guard in implementation: 100% over-discount goes negative
        assert discount(100, 150) == -50.0

    def test_zero_price(self):
        assert discount(0, 25) == 0.0

    def test_negative_price(self):
        assert discount(-100, 10) == -90.0

    def test_result_rounded_to_two_decimals(self):
        # 19.99 * 0.9 = 17.991 -> 17.99
        assert discount(19.99, 10) == 17.99

    def test_fractional_percent(self):
        assert discount(200, 12.5) == 175.0

    def test_rounding_half_to_even(self):
        # Python's round() uses banker's rounding: round(0.125, 2) == 0.12
        assert discount(1, 87.5) == 0.12

    def test_returns_float(self):
        assert isinstance(discount(10, 5), float)


# ---------------------------------------------------------------------------
# Cross-function consistency
# ---------------------------------------------------------------------------

class TestConsistency:
    def test_tax_then_discount_round_trips(self):
        # 100 +10% then -10% is not exactly 100 due to compounding
        assert with_tax(100, 0.1) == 110.0
        assert discount(110.0, 10) == 99.0

    def test_discount_then_tax_symmetry(self):
        # discount(100, 10) then with_tax(., 1/9) recovers ~100
        assert with_tax(discount(100, 10), 1 / 9) == 100.0