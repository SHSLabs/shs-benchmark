import pytest

from strutil import repeat, shout, whisper


@pytest.mark.parametrize(
    "text, expected",
    [
        ("hello", "HELLO!"),
        ("Hello, World", "HELLO, WORLD!"),
        ("", "!"),
        ("123", "123!"),
        ("already upper", "ALREADY UPPER!"),
        ("mixed Case 42!", "MIXED CASE 42!!"),
        ("  padded  ", "  PADDED  !"),
        ("tab\tand\nnewline", "TAB\tAND\nNEWLINE!"),
        ("café", "CAFÉ!"),
        ("日本語", "日本語!"),
        ("ß", "SS!"),
    ],
)
def test_shout(text, expected):
    assert shout(text) == expected


def test_shout_appends_exactly_one_bang():
    assert shout("ok").count("!") == 1


def test_shout_does_not_mutate_input():
    text = "keep me"
    shout(text)
    assert text == "keep me"


def test_shout_rejects_non_string():
    with pytest.raises(AttributeError):
        shout(42)


def test_shout_is_not_idempotent():
    assert shout(shout("hello")) == "HELLO!!"


def test_shout_preserves_length_plus_one():
    for text in ("", "a", "hello", "  padded  "):
        assert len(shout(text)) == len(text) + 1


@pytest.mark.parametrize(
    "text, expected",
    [
        ("HELLO", "hello"),
        ("Hello, World", "hello, world"),
        ("", ""),
        ("123", "123"),
        ("already lower", "already lower"),
        ("MiXeD CaSe 42!", "mixed case 42!"),
        ("  padded  ", "  padded  "),
        ("tab\tand\nnewline", "tab\tand\nnewline"),
        ("CAFÉ", "café"),
        ("日本語", "日本語"),
        ("İ", "i̇"),
    ],
)
def test_whisper(text, expected):
    assert whisper(text) == expected


def test_whisper_does_not_mutate_input():
    text = "KEEP ME"
    whisper(text)
    assert text == "KEEP ME"


def test_whisper_rejects_non_string():
    with pytest.raises(AttributeError):
        whisper(42)


def test_whisper_is_idempotent():
    assert whisper(whisper("MiXeD")) == whisper("MiXeD")


def test_whisper_never_grows_the_string():
    for text in ("", "a", "HELLO", "CAFÉ"):
        assert len(whisper(text)) <= len(text)


def test_whisper_can_grow_a_string_via_casefolding():
    assert whisper("İ") == "i̇"
    assert len(whisper("İ")) == 2


def test_shout_then_whisper_lowercases_and_keeps_one_bang():
    for text in ("hello", "Hello, World", "123", "  padded  "):
        assert whisper(shout(text)) == text.lower() + "!"


@pytest.mark.parametrize(
    "text, n, expected",
    [
        ("ab", 3, "ababab"),
        ("", 5, ""),
        ("", 0, ""),
        ("x", 0, ""),
        ("x", 1, "x"),
        ("ab", 1, "ab"),
        ("a b", 2, "a ba b"),
        ("日本語", 2, "日本語日本語"),
    ],
)
def test_repeat(text, n, expected):
    assert repeat(text, n) == expected


@pytest.mark.parametrize("n", [-1, -5])
def test_repeat_negative_count_is_empty(n):
    assert repeat("abc", n) == ""


def test_repeat_is_not_idempotent_for_n_greater_than_one():
    assert repeat("ab", 2) != "ab"


def test_repeat_rejects_non_string_count():
    with pytest.raises(TypeError):
        repeat("ab", 1.5)


def test_repeat_rejects_unsupported_text():
    with pytest.raises(TypeError):
        repeat(None, 2)


def test_repeat_treats_bool_as_int():
    assert repeat("ab", True) == "ab"
    assert repeat("ab", False) == ""


def test_repeat_overflow_raises():
    with pytest.raises(OverflowError):
        repeat("ab", 2**62)


def test_repeat_length_is_scaled_by_count():
    for n in (0, 1, 2, 7):
        assert len(repeat("abc", n)) == 3 * n


def test_repeat_is_a_prefix_of_a_larger_repeat():
    assert repeat("ab", 4).startswith(repeat("ab", 2))