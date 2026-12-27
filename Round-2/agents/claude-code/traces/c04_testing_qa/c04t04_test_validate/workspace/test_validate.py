"""Tests for the public API of validate.py: is_email and is_adult.

These tests pin the behaviour of the implementation as written, including the
loose corners of its email check, so that any future tightening of validate.py
shows up as a deliberate, visible test change rather than a silent regression.
"""

from decimal import Decimal
from fractions import Fraction

import pytest

import validate


class TestIsEmail:
    @pytest.mark.parametrize(
        "email",
        [
            "a@b.com",
            "user@example.com",
            "first.last@domain.org",
            "user+tag@example.com",
            "user_123@sub.domain.example.io",
            "A@B.COM",
            "UPPER.CASE@EXAMPLE.COM",
            "a@b.c",
            "a@b.co.uk",
            "a@b.c.d.e",
            "1@2.3",
            "0@0.0",
        ],
    )
    def test_accepts_strings_with_at_and_dotted_domain(self, email):
        assert validate.is_email(email) is True

    @pytest.mark.parametrize(
        "value",
        [
            "",
            "plainaddress",
            "no-at-sign.example.com",
            "a@b",
            "a@",
            "@",
            "a@b@",
            "a@b@c",
            "a@b.c@d",
            "user@localhost",
            "user@domain com",
            "user@domain,com",
            "user@domain;com",
            "user@domain:com",
        ],
    )
    def test_rejects_strings_without_a_dot_after_the_last_at(self, value):
        assert validate.is_email(value) is False

    @pytest.mark.parametrize(
        "value",
        [
            "@b.com",
            "a@b.",
            "@b.",
            "a@b..com",
            "a@b.c.",
            "a@b.c m",
            "a@b.c;m",
            "a@b.c:m",
            "a@b.c m m",
            "a@b.c\n",
            "a@b.c ",
            "a@b.c\t",
            "a@b.c\r\n",
            "a@b.c.com",
            "a@b.c.d.e.f.g.h.i.j.k.l.m.n.o.p.q.r.s.t.u.v.w.x.y.z",
        ],
    )
    def test_accepts_malformed_but_dotted_domains(self, value):
        # is_email only requires a '.' somewhere after the final '@'; it does
        # not validate the local part, the domain shape, or reject whitespace.
        assert validate.is_email(value) is True

    @pytest.mark.parametrize(
        "value",
        [
            " spaced@domain.com",
            "user@domain.com:8080",
            "user@domain.com,other@domain.com",
            "user@domain.com (work)",
            "user@domain.com<other@domain.com>",
            "user@domain.com\n",
            "user@domain.com ",
            " user@domain.com",
            "user name@domain.com",
            "user@domain..com",
            "user@.com",
            "user@domain.com.",
            "user@.com.",
            "user@domain.c m",
            "user@domain.c;m",
            "user@domain.c:m",
            "user@domain.c m m",
            "user@localhost.localdomain",
        ],
    )
    def test_accepts_values_that_are_not_valid_addresses(self, value):
        # Leading/trailing whitespace, ports, display names, commas and empty
        # domain labels all pass, because only the final '@'-split segment is
        # inspected for a dot.
        assert validate.is_email(value) is True

    @pytest.mark.parametrize(
        "value",
        [
            "a@@b.com",
            "a@b@c.com",
            "a@b.com@c.org",
            "@@b.com",
            "@@.",
        ],
    )
    def test_only_the_last_at_sign_is_considered(self, value):
        # split('@')[-1] means earlier '@' characters are ignored entirely.
        assert validate.is_email(value) is True

    @pytest.mark.parametrize("value", [None, 123, 1.5, True, object()])
    def test_raises_type_error_for_non_string_input(self, value):
        with pytest.raises(TypeError):
            validate.is_email(value)

    def test_raises_type_error_for_bytes(self):
        # bytes are iterable, but the '.' literal is str, so the membership
        # test fails with a TypeError rather than returning a bool.
        with pytest.raises(TypeError):
            validate.is_email(b"a@b.com")

    def test_returns_a_bool_for_string_input(self):
        assert isinstance(validate.is_email("a@b.com"), bool)
        assert isinstance(validate.is_email("nope"), bool)

    def test_does_not_mutate_input(self):
        value = "user@example.com"
        validate.is_email(value)
        assert value == "user@example.com"


class TestIsAdult:
    @pytest.mark.parametrize("age", [18, 19, 21, 65, 100, 1000])
    def test_accepts_ages_at_or_above_eighteen(self, age):
        assert validate.is_adult(age) is True

    @pytest.mark.parametrize("age", [-100, -1, 0, 1, 12, 17])
    def test_rejects_ages_below_eighteen(self, age):
        assert validate.is_adult(age) is False

    @pytest.mark.parametrize(
        ("age", "expected"),
        [
            (17.0, False),
            (17.5, False),
            (17.999999, False),
            (18.0, True),
            (18.000001, True),
            (18.5, True),
            (-0.5, False),
            (0.0, False),
        ],
    )
    def test_handles_float_ages(self, age, expected):
        assert validate.is_adult(age) is expected

    @pytest.mark.parametrize(
        ("age", "expected"),
        [
            (Fraction(18), True),
            (Fraction(37, 2), True),
            (Fraction(35, 2), False),
            (Fraction(17499, 1000), False),
        ],
    )
    def test_handles_fraction_ages(self, age, expected):
        assert validate.is_adult(age) is expected

    @pytest.mark.parametrize(
        ("age", "expected"),
        [
            (Decimal(18), True),
            (Decimal("18.0"), True),
            (Decimal("17.9"), False),
        ],
    )
    def test_handles_decimal_ages(self, age, expected):
        assert validate.is_adult(age) is expected

    @pytest.mark.parametrize(("age", "expected"), [(True, False), (False, False)])
    def test_treats_bools_as_integers(self, age, expected):
        # bool is a subclass of int: True == 1 and False == 0, so neither
        # reaches the 18 threshold.
        assert validate.is_adult(age) is expected

    @pytest.mark.parametrize("age", [None, "18", "18.0", "", [], {}, object()])
    def test_raises_type_error_for_unordered_input(self, age):
        with pytest.raises(TypeError):
            validate.is_adult(age)

    def test_returns_a_bool(self):
        assert isinstance(validate.is_adult(18), bool)
        assert isinstance(validate.is_adult(17), bool)

    def test_boundary_is_exactly_eighteen(self):
        assert validate.is_adult(17) is False
        assert validate.is_adult(18) is True