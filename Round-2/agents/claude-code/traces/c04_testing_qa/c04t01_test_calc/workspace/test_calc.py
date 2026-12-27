import pytest

from calc import add, div, mul, sub

BUILTINS = {
    "add": lambda x, y: x + y,
    "sub": lambda x, y: x - y,
    "mul": lambda x, y: x * y,
}

OPERAND_PAIRS = [
    (2, 3),
    (-2, -3),
    (0, 0),
    (1, 0),
    (0, 1),
    (-5, 5),
    (2.5, 0.5),
    (1e308, 1e308),
    (10**20, 7),
]


@pytest.mark.parametrize("name,op", sorted(BUILTINS.items()))
@pytest.mark.parametrize("a,b", OPERAND_PAIRS)
def test_matches_python_operator(name, op, a, b):
    """Each function must agree with the builtin operator it wraps."""
    assert op(a, b) == BUILTINS[name](a, b)


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (2, 3, 5),
        (-2, -3, -5),
        (0, 0, 0),
        (1, 0, 1),
        (0, 1, 1),
        (-5, 5, 0),
        (2.5, 0.5, 3.0),
        (0.1, 0.2, 0.1 + 0.2),
        (10**20, 10**20, 2 * 10**20),
    ],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (3, 2, 1),
        (2, 3, -1),
        (0, 0, 0),
        (0, 5, -5),
        (5, 0, 5),
        (-5, -5, 0),
        (2.5, 0.5, 2.0),
        (-2.5, -2.5, 0.0),
        (10**20, 1, 10**20 - 1),
    ],
)
def test_sub(a, b, expected):
    assert sub(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (3, 2, 6),
        (2, 3, 6),
        (0, 5, 0),
        (5, 0, 0),
        (-3, 2, -6),
        (3, -2, -6),
        (-3, -2, 6),
        (1, 1, 1),
        (2.5, 4, 10.0),
        (0.1, 3, 0.1 * 3),
        (2**53, 2, 2**54),
    ],
)
def test_mul(a, b, expected):
    assert mul(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (6, 3, 2.0),
        (7, 2, 3.5),
        (1, 3, 1 / 3),
        (-6, 3, -2.0),
        (6, -3, -2.0),
        (-6, -3, 2.0),
        (0, 5, 0.0),
        (0.5, 0.25, 2.0),
        (1, 7, 1 / 7),
        (10**20, 10**19, 10.0),
    ],
)
def test_div(a, b, expected):
    result = div(a, b)
    assert result == expected
    assert isinstance(result, float)


def test_div_always_returns_float():
    assert isinstance(div(6, 3), float)
    assert isinstance(div(1, 3), float)


@pytest.mark.parametrize("b", [0, 0.0, -0.0])
def test_div_by_zero_raises(b):
    with pytest.raises(ZeroDivisionError):
        div(1, b)


def test_div_by_zero_raises_for_zero_numerator():
    with pytest.raises(ZeroDivisionError):
        div(0, 0)


def test_add_is_commutative():
    assert add(3, 7) == add(7, 3)


def test_mul_is_commutative():
    assert mul(3, 7) == mul(7, 3)


def test_sub_is_not_commutative():
    assert sub(3, 7) != sub(7, 3)


def test_add_is_identity_with_zero():
    assert add(42, 0) == 42
    assert add(0, 42) == 42


def test_mul_is_identity_with_one():
    assert mul(42, 1) == 42
    assert mul(1, 42) == 42


def test_sub_is_right_identity_with_zero():
    assert sub(42, 0) == 42


def test_div_is_right_identity_with_one():
    assert div(42, 1) == 42.0


def test_add_accepts_mixed_int_and_float():
    assert add(1, 0.5) == 1.5
    assert add(0.5, 1) == 1.5


def test_add_concatenates_strings():
    """add is untyped: it delegates to +, so strings concatenate."""
    assert add("a", "b") == "ab"


def test_add_concatenates_lists():
    assert add([1], [2]) == [1, 2]


def test_mul_repeats_lists():
    assert mul([1, 2], 3) == [1, 2, 1, 2, 1, 2]


def test_mul_repeats_strings():
    assert mul("ab", 2) == "abab"


def test_sub_rejects_mixed_types():
    with pytest.raises(TypeError):
        sub(1, "a")


def test_div_rejects_mixed_types():
    with pytest.raises(TypeError):
        div(1, "a")


def test_functions_do_not_mutate_arguments():
    a, b = [1, 2], [3, 4]
    add(a, b)
    assert a == [1, 2]
    assert b == [3, 4]


def test_functions_are_distinct_implementations():
    """Guards against a copy-paste bug wiring two names to the same body."""
    results = {add(2, 3), sub(2, 3), mul(2, 3), div(2, 3)}
    assert len(results) == 4


def test_all_four_functions_are_callable():
    for fn in (add, sub, mul, div):
        assert callable(fn)