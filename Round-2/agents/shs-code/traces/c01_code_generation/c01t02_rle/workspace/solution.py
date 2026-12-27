"""Run-length encoding utility.

Provides rle_encode(s): encodes consecutive runs of characters as
<char><count>, e.g. 'aaabbc' -> 'a3b2c1'. Empty string encodes to ''.
Digits and other characters are treated like any other character.
"""


def rle_encode(s):
    """Run-length encode a string.

    Args:
        s: The string to encode.

    Returns:
        The run-length encoded string, e.g. 'aaabbc' -> 'a3b2c1'.
        An empty string returns ''.
    """
    if not s:
        return ''
    parts = []
    current = s[0]
    count = 1
    for ch in s[1:]:
        if ch == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current = ch
            count = 1
    parts.append(f"{current}{count}")
    return ''.join(parts)