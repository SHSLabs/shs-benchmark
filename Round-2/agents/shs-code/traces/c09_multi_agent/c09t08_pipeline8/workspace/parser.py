"""Parser role: turn raw text into a list of ints."""

import re

_TOKEN_RE = re.compile(r"[+-]?\d+")


def parse(text):
    """Parse comma/space separated text into a list of ints.

    Accepts any mix of commas and whitespace as separators
    (e.g. "1, 2 3,4"). Empty or blank input returns [].
    Raises ValueError for tokens that are not integers.
    """
    if text is None:
        return []
    tokens = [t for t in re.split(r"[,\s]+", text.strip()) if t]
    nums = []
    for tok in tokens:
        if not _TOKEN_RE.fullmatch(tok):
            raise ValueError(f"not an integer: {tok!r}")
        nums.append(int(tok))
    return nums