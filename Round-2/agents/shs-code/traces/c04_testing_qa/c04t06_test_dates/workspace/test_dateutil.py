"""Tests for dateutil.py — covers every public function: is_leap, days_in_feb."""
import pytest

from dateutil import is_leap, days_in_feb


class TestIsLeap:
    """Edge cases for the Gregorian leap-year rule."""

    @pytest.mark.parametrize("year", [1600, 2000, 2400, -400, 0])
    def test_divisible_by_400_is_leap(self, year):
        assert is_leap(year) is True

    @pytest.mark.parametrize("year", [1700, 1800, 1900, 2100, 2200, 2300])
    def test_divisible_by_100_not_400_is_not_leap(self, year):
        assert is_leap(year) is False

    @pytest.mark.parametrize("year", [1996, 2004, 2020, 2024, 4, 8])
    def test_divisible_by_4_not_100_is_leap(self, year):
        assert is_leap(year) is True

    @pytest.mark.parametrize("year", [1999, 2001, 2023, 2025, 1, 3])
    def test_not_divisible_by_4_is_not_leap(self, year):
        assert is_leap(year) is False

    def test_returns_bool(self):
        assert isinstance(is_leap(2024), bool)
        assert isinstance(is_leap(2023), bool)

    def test_matches_stdlib_calendar(self):
        import calendar
        for year in range(1, 2101):
            assert is_leap(year) == calendar.isleap(year)


class TestDaysInFeb:
    """days_in_feb must agree with is_leap and known values."""

    @pytest.mark.parametrize("year", [2000, 2004, 2020, 2024, 1600, 2400])
    def test_leap_years_have_29_days(self, year):
        assert days_in_feb(year) == 29

    @pytest.mark.parametrize("year", [1900, 2100, 2001, 2023, 1999])
    def test_common_years_have_28_days(self, year):
        assert days_in_feb(year) == 28

    @pytest.mark.parametrize("year", range(1900, 2101))
    def test_consistent_with_is_leap(self, year):
        assert days_in_feb(year) == (29 if is_leap(year) else 28)

    def test_return_type_is_int(self):
        assert isinstance(days_in_feb(2024), int)
        assert isinstance(days_in_feb(2023), int)