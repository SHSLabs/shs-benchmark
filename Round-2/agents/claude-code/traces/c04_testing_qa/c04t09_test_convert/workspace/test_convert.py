import math

import pytest

from convert import kg_to_lb, km_to_miles

KM_PER_MILE = 0.621371
KG_PER_LB = 2.20462


@pytest.mark.parametrize(
    "km, expected",
    [
        (0, 0.0),
        (1, 0.621),
        (2, 1.243),
        (0.5, 0.311),
        (1.5, 0.932),
        (2.5, 1.553),
        (100, 62.137),
        (42.195, 26.219),
        (1000, 621.371),
        (12345.6789, 7671.247),
        (1000000, 621371.0),
    ],
)
def test_km_to_miles_known_values(km, expected):
    assert km_to_miles(km) == expected


@pytest.mark.parametrize(
    "kg, expected",
    [
        (0, 0.0),
        (1, 2.205),
        (2, 4.409),
        (0.5, 1.102),
        (1.5, 3.307),
        (2.5, 5.512),
        (100, 220.462),
        (42.195, 93.024),
        (1000, 2204.62),
        (12345.6789, 27217.531),
        (1000000, 2204620.0),
    ],
)
def test_kg_to_lb_known_values(kg, expected):
    assert kg_to_lb(kg) == expected


@pytest.mark.parametrize("km", [-1, -5, -0.5, -42.195, -1000])
def test_km_to_miles_negative(km):
    assert km_to_miles(km) == pytest.approx(km * KM_PER_MILE, abs=5e-4)
    assert km_to_miles(km) < 0


@pytest.mark.parametrize("kg", [-1, -5, -0.5, -42.195, -1000])
def test_kg_to_lb_negative(kg):
    assert kg_to_lb(kg) == pytest.approx(kg * KG_PER_LB, abs=5e-4)
    assert kg_to_lb(kg) < 0


@pytest.mark.parametrize("value", [0, 0.0, -0.0])
def test_zero_maps_to_zero(value):
    assert km_to_miles(value) == 0.0
    assert kg_to_lb(value) == 0.0


@pytest.mark.parametrize("value", [0.0001, 1e-05, 1e-09])
def test_tiny_values_round_to_zero(value):
    assert km_to_miles(value) == 0.0
    assert kg_to_lb(value) == 0.0


def test_smallest_value_that_still_rounds_up():
    assert km_to_miles(0.001) == 0.001
    assert kg_to_lb(0.001) == 0.002


@pytest.mark.parametrize("value", [0.0005, 0.0015, 0.0025])
def test_halfway_values_round_to_even(value):
    assert km_to_miles(value) == round(value * KM_PER_MILE, 3)
    assert kg_to_lb(value) == round(value * KG_PER_LB, 3)


@pytest.mark.parametrize("value", [1, 1.5, 2.5, 100, 42.195, 1000])
def test_results_are_rounded_to_three_decimals(value):
    for result in (km_to_miles(value), kg_to_lb(value)):
        assert result == round(result, 3)


@pytest.mark.parametrize("value", [1, 3.75, 100, 999.999])
def test_matches_unrounded_product(value):
    assert km_to_miles(value) == round(value * KM_PER_MILE, 3)
    assert kg_to_lb(value) == round(value * KG_PER_LB, 3)


def test_km_to_miles_returns_float():
    assert isinstance(km_to_miles(1), float)


def test_kg_to_lb_returns_float():
    assert isinstance(kg_to_lb(1), float)


def test_km_to_miles_accepts_int_and_returns_same_for_one():
    assert km_to_miles(1) == 0.621


def test_kg_to_lb_accepts_int():
    assert kg_to_lb(1) == 2.205


def test_km_to_miles_is_consistent_with_itself():
    assert km_to_miles(10) == km_to_miles(10.0)


def test_kg_to_lb_is_consistent_with_itself():
    assert kg_to_lb(10) == kg_to_lb(10.0)


def test_km_to_miles_is_monotonic():
    values = [km_to_miles(km) for km in range(0, 50)]
    assert values == sorted(values)


def test_kg_to_lb_is_monotonic():
    values = [kg_to_lb(kg) for kg in range(0, 50)]
    assert values == sorted(values)


def test_km_to_miles_round_trip():
    assert km_to_miles(km_to_miles(100) / KM_PER_MILE) == pytest.approx(100 * KM_PER_MILE, abs=1e-3)


def test_kg_to_lb_round_trip():
    assert kg_to_lb(kg_to_lb(100) / KG_PER_LB) == pytest.approx(100 * KG_PER_LB, abs=1e-3)


def test_km_to_miles_with_infinity():
    assert km_to_miles(math.inf) == math.inf


def test_kg_to_lb_with_infinity():
    assert kg_to_lb(math.inf) == math.inf


def test_km_to_miles_with_negative_infinity():
    assert km_to_miles(-math.inf) == -math.inf


def test_kg_to_lb_with_negative_infinity():
    assert kg_to_lb(-math.inf) == -math.inf


def test_km_to_miles_with_nan():
    assert math.isnan(km_to_miles(math.nan))


def test_kg_to_lb_with_nan():
    assert math.isnan(kg_to_lb(math.nan))


@pytest.mark.parametrize("bad", ["1", None, [], {}, object()])
def test_km_to_miles_rejects_non_numeric(bad):
    with pytest.raises(TypeError):
        km_to_miles(bad)


@pytest.mark.parametrize("bad", ["1", None, [], {}, object()])
def test_kg_to_lb_rejects_non_numeric(bad):
    with pytest.raises(TypeError):
        kg_to_lb(bad)


def test_km_to_miles_does_not_mutate_input():
    km = 10
    km_to_miles(km)
    assert km == 10


def test_kg_to_lb_does_not_mutate_input():
    kg = 10
    kg_to_lb(kg)
    assert kg == 10


def test_km_to_miles_has_no_side_effects_on_repeated_calls():
    assert km_to_miles(7) == km_to_miles(7) == km_to_miles(7)


def test_kg_to_lb_has_no_side_effects_on_repeated_calls():
    assert kg_to_lb(7) == kg_to_lb(7) == kg_to_lb(7)