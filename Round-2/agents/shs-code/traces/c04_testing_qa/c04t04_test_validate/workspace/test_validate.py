"""Tests for validate.py — covers every public function: is_email, is_adult.

Tests are written against the actual behaviour of the given implementation:

    def is_email(s): return '@' in s and '.' in s.split('@')[-1]
    def is_adult(age): return age>=18
"""

import pytest

from validate import is_adult, is_email


# ---------------------------------------------------------------------------
# is_email
# ---------------------------------------------------------------------------

class TestIsEmail:
    """Behaviour of is_email: '@' present AND a '.' in the domain part."""

    @pytest.mark.parametrize(
        "email",
        [
            "user@example.com",
            "first.last@sub.domain.org",
            "a@b.c",
            "UPPER@CASE.COM",
            "user+tag@example.co.uk",
            "123@numbers.123",
        ],
    )
    def test_valid_emails(self, email):
        assert is_email(email) is True

    @pytest.mark.parametrize(
        "s",
        [
            "plainaddress",          # no '@'
            "user.example.com",      # no '@'
            "user@domaincom",        # '@' but no '.' in domain
            "user@domain",           # '@' but no '.' in domain
            "user.name@domain",      # dot before '@' does not count
            "",                      # empty string
            "@",                     # only '@'
        ],
    )
    def test_invalid_emails(self, s):
        assert is_email(s) is False

    @pytest.mark.parametrize(
        "s",
        [
            # The implementation is intentionally loose: it only requires
            # '@' somewhere and a '.' in the segment after the last '@'.
            "@.",                    # '@' and '.' present
            "user@.com",             # dot immediately after '@'
            "user @example.com",     # space before '@'
            "user@exa mple.com",     # space in domain
        ],
    )
    def test_loose_acceptance_edge_cases(self, s):
        # Documents current (permissive) behaviour of the given implementation.
        assert is_email(s) is True

    def test_dot_must_be_after_at_sign(self):
        # The '.' check applies only to the part after the LAST '@'.
        assert is_email("a.b@c") is False
        assert is_email("a@b.c") is True

    def test_only_part_after_last_at_matters(self):
        # Multiple '@' signs: implementation splits on '@' and checks the
        # final segment only.
        assert is_email("a@b@c.d") is True
        assert is_email("a@b@c") is False

    def test_returns_bool(self):
        assert isinstance(is_email("a@b.c"), bool)
        assert isinstance(is_email("nope"), bool)

    def test_non_string_raises_type_error(self):
        # '@' in <int> is not supported -> TypeError
        with pytest.raises(TypeError):
            is_email(123)


# ---------------------------------------------------------------------------
# is_adult
# ---------------------------------------------------------------------------

class TestIsAdult:
    """Behaviour of is_adult: age >= 18."""

    @pytest.mark.parametrize("age", [18, 19, 21, 65, 100, 10**9])
    def test_adult_ages(self, age):
        assert is_adult(age) is True

    @pytest.mark.parametrize("age", [0, 1, 17, -1, -100])
    def test_minor_ages(self, age):
        assert is_adult(age) is False

    def test_boundary_is_exactly_18(self):
        assert is_adult(17) is False
        assert is_adult(18) is True
        assert is_adult(19) is True

    def test_float_ages(self):
        assert is_adult(17.9) is False
        assert is_adult(18.0) is True
        assert is_adult(18.5) is True

    def test_returns_bool(self):
        assert isinstance(is_adult(18), bool)
        assert isinstance(is_adult(17), bool)

    def test_non_comparable_raises_type_error(self):
        with pytest.raises(TypeError):
            is_adult("18")