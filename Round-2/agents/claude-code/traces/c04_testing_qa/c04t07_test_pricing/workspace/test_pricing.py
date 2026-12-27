"""Tests for the public surface of pricing.py: with_tax() and discount()."""

import math
from decimal import Decimal

import pytest

import pricing
from pricing import discount, with_tax


class TestModuleSurface:
    def test_public_api_is_exactly_with_tax_and_discount(self):
        public = {name for name in dir(pricing) if not name.startswith("_")}
        assert public == {"with_tax", "discount"}

    def test_with_tax_default_rate_is_ten_percent(self):
        assert with_tax(100) == with_tax(100, 0.1)

    def test_discount_has_no_default_for_pct(self):
        with pytest.raises(TypeError):
            discount(100)


class TestWithTax:
    @pytest.mark.parametrize(
        "price, rate, expected",
        [
            (100, 0.1, 110.0),
            (100, 0.0, 100),
            (100, 0.0825, 108.25),
            (19.99, 0.1, 21.99),
            (0, 0.1, 0.0),
            (100, 1, 200),
            (100, -0.1, 90.0),
            (-100, 0.1, -110.0),
            (100, -0.5, 50.0),
            (1e12, 0.1, 1100000000000.0),
        ],
    )
    def test_returns_expected_amount(self, price, rate, expected):
        assert with_tax(price, rate) == expected

    def test_default_rate_applies_when_omitted(self):
        assert with_tax(50) == 55.0

    def test_rate_is_positional_or_keyword(self):
        assert with_tax(100, 0.25) == with_tax(100, rate=0.25) == 125.0

    def test_result_is_rounded_to_two_places(self):
        assert with_tax(1.115, 0.1) == 1.23
        assert with_tax(10.0, 0.005) == 10.05

    def test_rounding_is_half_to_even_on_binary_floats(self):
        # round() sees the true binary value, not the decimal literal:
        # 0.125 is exact and ties-to-even, 0.135 is stored slightly high.
        assert with_tax(0.125, 0) == 0.12
        assert with_tax(0.135, 0) == 0.14
        assert with_tax(2.675, 0) == 2.67

    def test_int_inputs_yield_int_result(self):
        # round() preserves the input type, so an int price with an int rate
        # stays int; callers must not assume a float.
        assert with_tax(100, 0) == 100
        assert isinstance(with_tax(100, 0), int)
        assert isinstance(with_tax(100, 1), int)

    def test_float_rate_always_yields_float(self):
        assert isinstance(with_tax(100, 0.0), float)
        assert isinstance(with_tax(100, 0.1), float)
        assert isinstance(with_tax(100, 1.0), float)

    def test_zero_rate_is_identity(self):
        for price in (0, 1, 19.99, 1234.56):
            assert with_tax(price, 0) == round(price, 2)

    def test_does_not_mutate_or_cache(self):
        price = 100.0
        assert with_tax(price) == 110.0
        assert with_tax(price) == 110.0
        assert price == 100.0

    @pytest.mark.parametrize("bad", ["100", None, Decimal("100.00")])
    def test_non_numeric_price_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            with_tax(bad)

    def test_bool_price_is_accepted_as_number(self):
        # bool subclasses int, so it flows through the arithmetic.
        assert with_tax(True) == 1.1


class TestDiscount:
    @pytest.mark.parametrize(
        "price, pct, expected",
        [
            (100, 0, 100.0),
            (100, 50, 50.0),
            (100, 100, 0.0),
            (100, 150, -50.0),
            (0, 50, 0.0),
            (19.99, 10, 17.99),
            (100, 33.333, 66.67),
            (100, 2.5, 97.5),
            (-100, 10, -90.0),
            (100, -10, 110.0),
        ],
    )
    def test_returns_expected_amount(self, price, pct, expected):
        assert discount(price, pct) == expected

    def test_pct_is_positional_or_keyword(self):
        assert discount(100, pct=20) == discount(100, 20) == 80.0

    def test_zero_pct_is_identity(self):
        for price in (0, 1, 19.99, 1234.56):
            assert discount(price, 0) == round(price, 2)

    def test_full_discount_is_zero(self):
        assert discount(49.95, 100) == 0.0

    def test_result_is_rounded_to_two_places(self):
        assert discount(1.0, 0.5) == 0.99
        assert discount(0.5, 50) == 0.25

    def test_rounding_is_half_to_even_on_binary_floats(self):
        assert discount(0.125, 0) == 0.12
        assert discount(2.675, 0) == 2.67

    def test_result_is_always_float(self):
        # Unlike with_tax, pct/100 is always a float, so the result never
        # collapses to int even for whole amounts.
        for price, pct in [(100, 0), (100, 50), (100, 100), (0, 50)]:
            result = discount(price, pct)
            assert isinstance(result, float)
            assert not isinstance(result, int)

    def test_tiny_pct_still_rounds_to_original(self):
        assert discount(100, 1e-12) == 100.0

    def test_does_not_mutate_or_cache(self):
        assert discount(100, 10) == 90.0
        assert discount(100, 10) == 90.0

    @pytest.mark.parametrize("bad", ["100", None, Decimal("100")])
    def test_non_numeric_price_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            discount(bad, 10)

    def test_missing_pct_raises_type_error(self):
        with pytest.raises(TypeError):
            discount(100)


class TestRelationships:
    def test_tax_and_discount_are_inverses_at_the_same_rate(self):
        assert with_tax(100, 0.1) == 110.0
        assert discount(110.0, 10) == 99.0  # not 100: the rates do not cancel

    def test_discount_of_pct_equals_with_tax_of_negative_rate(self):
        for price in (10, 19.99, 250.0):
            assert discount(price, 15) == with_tax(price, -0.15)

    def test_both_return_at_most_two_decimal_places(self):
        for price in (19.99, 0.01, 1234.567, 7.77):
            for value in (with_tax(price), discount(price, 33.3)):
                assert value == round(value, 2)
                assert math.isclose(value, round(value, 2), abs_tol=1e-9)