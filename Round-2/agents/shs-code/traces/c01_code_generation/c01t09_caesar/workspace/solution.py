"""Caesar cipher shift utility.

Provides ``caesar(text, shift)`` which shifts ASCII letters by ``shift``
positions, wrapping within a-z / A-Z and preserving case. Non-letter
characters are left unchanged. Negative shifts are supported.
"""

__all__ = ["caesar"]


def caesar(text, shift):
    """Return ``text`` with each letter shifted by ``shift`` positions.

    Letters wrap within their own case block (a-z, A-Z); non-letters are
    unchanged. ``shift`` may be negative or larger than 26.
    """
    shift %= 26
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - 97 + shift) % 26 + 97))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)