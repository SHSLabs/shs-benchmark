"""Tests for convert.py — covers every public function (km_to_miles, kg_to_lb)."""
import math

import pytest

from convert import kg_to_lb, km_to_miles


# ---------------------------------------------------------------------------
# km_to_miles
# ---------------------------------------------------------------------------
class TestKmToMiles:
    def test_known_value_1_km(self):
        assert km_to_miles(1) == 0.621

    def test_known_value_10_km(self):
        assert km_to_miles(10) == 6.214

    def test_marathon_42_195_km(self):
        # 42.195 km * 0.621371 = 26.2186... -> rounds to 26.219
        assert km_to_miles(42.195) == 26.219

    def test_zero(self):
        assert km_to_miles(0) == 0.0

    def test_negative_value(self):
        assert km_to_miles(-5) == -3.107

    def test_fractional_input(self):
        assert km_to_miles(0.5) == 0.311

    def test_result_always_rounded_to_3_decimals(self):
        for km in (1.23456, 7.891, 100.0, 0.001):
            result = km_to_miles(km)
            assert result == round(result, 3)

    def test_matches_reference_formula(self):
        for km in (0.1, 2.5, 13.0, 999.999):
            assert km_to_miles(km) == round(km * 0.621371, 3)

    def test_large_value(self):
        assert km_to_miles(1_000_000) == 621371.0

    def test_returns_float(self):
        assert isinstance(km_to_miles(1), float)


# ---------------------------------------------------------------------------
# kg_to_lb
# ---------------------------------------------------------------------------
class TestKgToLb:
    def test_known_value_1_kg(self):
        assert kg_to_lb(1) == 2.205

    def test_known_value_10_kg(self):
        assert kg_to_lb(10) == 22.046

    def test_zero(self):
        assert kg_to_lb(0) == 0.0

    def test_negative_value(self):
        assert kg_to_lb(-3) == -6.614

    def test_fractional_input(self):
        assert kg_to_lb(0.5) == 1.102

    def test_result_always_rounded_to_3_decimals(self):
        for kg in (1.23456, 7.891, 100.0, 0.001):
            result = kg_to_lb(kg)
            assert result == round(result, 3)

    def test_matches_reference_formula(self):
        for kg in (0.1, 2.5, 13.0, 999.999):
            assert kg_to_lb(kg) == round(kg * 2.20462, 3)

    def test_large_value(self):
        assert kg_to_lb(1_000_000) == 2204620.0

    def test_returns_float(self):
        assert isinstance(kg_to_lb(1), float)


# ---------------------------------------------------------------------------
# Cross-checks / edge cases
# ---------------------------------------------------------------------------
def test_conversion_factors_differ():
    # Sanity: the two functions use different factors and are not interchangeable.
    assert km_to_miles(1) != kg_to_lb(1)


@pytest.mark.parametrize("value", [0, 1, -1, 0.001, 1e6, -1e6])
def test_no_nan_or_inf_for_edge_inputs(value):
    assert not math.isnan(km_to_miles(value))
    assert not math.isnan(kg_to_lb(value))
    assert not math.isinf(km_to_miles(value))
    assert not math.isinf(kg_to_lb(value))
