"""Tests for the public API of dateutil.py: is_leap and days_in_feb."""

import calendar
import datetime
import importlib.util
import math
import os
import sys

import pytest

# The module under test is named "dateutil", which collides with the installed
# python-dateutil package. Load it by path so the tests exercise this file and
# not whatever else happens to answer to that name.
_MODULE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dateutil.py")
_spec = importlib.util.spec_from_file_location("dateutil_under_test", _MODULE_PATH)
dateutil = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dateutil)

is_leap = dateutil.is_leap
days_in_feb = dateutil.days_in_feb

# The Gregorian calendar repeats exactly every 400 years, so any year is
# equivalent to its residue in [0, 400).
CYCLE = 400

# Years that are leap under the rule, spanning every branch of it.
LEAP_YEARS = [
    4, 8, 2024, 2400,  # divisible by 4, not by 100
    1600, 2000, 2400,  # divisible by 400
    0, -4, -400, -2000,  # the same branches on the non-positive side
]

# Years that are not leap, one per way a year can fail the rule.
NON_LEAP_YEARS = [
    1, 2023, 2025, 99,  # not divisible by 4
    100, 200, 1900, 2100, 2200, 2300, 2500,  # divisible by 100 but not 400
    -1, -200, -100,  # the same branches on the non-positive side
]


def test_public_api_is_present_and_callable():
    assert callable(is_leap)
    assert callable(days_in_feb)


@pytest.mark.parametrize("year", LEAP_YEARS)
def test_is_leap_true_for_leap_years(year):
    assert is_leap(year) is True


@pytest.mark.parametrize("year", NON_LEAP_YEARS)
def test_is_leap_false_for_non_leap_years(year):
    assert is_leap(year) is False


@pytest.mark.parametrize("year", LEAP_YEARS + NON_LEAP_YEARS)
def test_is_leap_returns_a_bool_not_a_truthy_value(year):
    # `is_leap(0)` is truthy for 0 and 400 alike; the result must be a real bool.
    assert isinstance(is_leap(year), bool)


def test_is_leap_agrees_with_calendar_over_a_full_cycle():
    for year in range(CYCLE):
        assert is_leap(year) is calendar.isleap(year), year


def test_is_leap_agrees_with_datetime_over_a_wide_range():
    for year in range(1, 9999):
        try:
            datetime.date(year, 2, 29)
            expected = True
        except ValueError:
            expected = False
        assert is_leap(year) is expected, year


def test_is_leap_is_periodic_with_period_400():
    for year in range(-1000, 10000):
        assert is_leap(year) is is_leap(year + CYCLE), year


def test_exactly_97_of_every_400_consecutive_years_are_leap():
    for start in (0, 1, 1601, 1901, 2000, -400):
        assert sum(is_leap(y) for y in range(start, start + CYCLE)) == 97, start


def test_leap_rule_branches_are_distinguishable():
    # Each of these isolates one clause of the rule; a wrong implementation
    # that drops or reorders a clause fails here.
    assert is_leap(2024) is True  # % 4 == 0
    assert is_leap(2023) is False  # % 4 != 0
    assert is_leap(1900) is False  # % 100 == 0 and % 400 != 0
    assert is_leap(2000) is True  # % 100 == 0 but % 400 == 0


def test_is_leap_handles_large_years():
    assert is_leap(10**6) is True
    assert is_leap(400004) is True
    assert is_leap(4100) is False
    assert is_leap(10**12 + 4) is True


def test_days_in_feb_is_29_for_leap_years():
    for year in LEAP_YEARS:
        assert days_in_feb(year) == 29, year


def test_days_in_feb_is_28_for_non_leap_years():
    for year in NON_LEAP_YEARS:
        assert days_in_feb(year) == 28, year


def test_days_in_feb_returns_an_int():
    for year in LEAP_YEARS + NON_LEAP_YEARS:
        assert isinstance(days_in_feb(year), int)
        assert not isinstance(days_in_feb(year), bool)


def test_days_in_feb_only_ever_returns_28_or_29():
    for year in range(-500, 500):
        assert days_in_feb(year) in (28, 29), year


def test_days_in_feb_agrees_with_calendar_over_a_full_cycle():
    for year in range(CYCLE):
        assert days_in_feb(year) == calendar.monthrange(year, 2)[1], year


def test_days_in_feb_agrees_with_a_real_feb_29_date():
    for year in range(1, 9999):
        try:
            datetime.date(year, 2, 29)
            expected = 29
        except ValueError:
            expected = 28
        assert days_in_feb(year) == expected, year


def test_days_in_feb_is_periodic_with_period_400():
    for year in range(-1000, 10000):
        assert days_in_feb(year) == days_in_feb(year + CYCLE), year


def test_days_in_feb_matches_is_leap():
    for year in range(-500, 500):
        assert days_in_feb(year) == (29 if is_leap(year) else 28), year


def test_days_in_feb_handles_large_years():
    assert days_in_feb(10**6) == 29
    assert days_in_feb(4100) == 28


def test_feb_29_is_valid_exactly_when_days_in_feb_is_29():
    for year in range(1, 9999):
        try:
            datetime.date(year, 2, days_in_feb(year))
        except ValueError:
            pytest.fail("days_in_feb(%d) is not a real February length" % year)


def test_is_leap_rejects_non_numeric_input():
    with pytest.raises(TypeError):
        is_leap("2024")
    with pytest.raises(TypeError):
        is_leap(None)
    with pytest.raises(TypeError):
        is_leap([2024])


def test_days_in_feb_rejects_non_numeric_input():
    with pytest.raises(TypeError):
        days_in_feb("2024")
    with pytest.raises(TypeError):
        days_in_feb(None)
    with pytest.raises(TypeError):
        days_in_feb([2024])


def test_is_leap_accepts_whole_floats_because_modulo_does():
    # Not a guarantee about the contract, just the observed behaviour: `%`
    # works on floats, so integral floats give the same answer as ints.
    for year in LEAP_YEARS + NON_LEAP_YEARS:
        assert is_leap(float(year)) is is_leap(year), year
        assert days_in_feb(float(year)) == days_in_feb(year), year


def test_module_exposes_no_other_public_names():
    public = {
        name
        for name, value in vars(dateutil).items()
        if not name.startswith("_")
        and not isinstance(value, type(sys))
        and getattr(value, "__module__", None) != "builtins"
    }
    assert public == {"is_leap", "days_in_feb"}


def test_public_functions_are_the_modules_own_definitions():
    # A later rebinding (e.g. `is_leap = lambda y: ...`) would otherwise slip
    # past the name check above while changing behaviour.
    for name, func in (("is_leap", is_leap), ("days_in_feb", days_in_feb)):
        assert func.__module__ == "dateutil_under_test", name
        assert func.__code__.co_filename == _MODULE_PATH, name


def test_module_has_no_import_side_effects_on_the_real_dateutil():
    # Guards against the name collision silently testing the wrong package.
    assert dateutil.__file__ == _MODULE_PATH
    assert not hasattr(dateutil, "tz")