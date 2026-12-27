import string

_LOWER = string.ascii_lowercase
_UPPER = string.ascii_uppercase


def caesar(text, shift):
    shift %= 26
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(_LOWER[(_LOWER.index(ch) + shift) % 26])
        elif "A" <= ch <= "Z":
            out.append(_UPPER[(_UPPER.index(ch) + shift) % 26])
        else:
            out.append(ch)
    return "".join(out)