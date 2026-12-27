"""Parser role: convert raw text into a list of ints."""

import re

_TOKEN_RE = re.compile(r"[+-]?\d+")


def parse(text):
    """Parse comma- and/or space-separated numbers into a list of ints.

    Empty or whitespace-only input returns [].
    Raises ValueError for tokens that are not integers.
    """
    if text is None:
        return []
    tokens = [t for t in re.split(r"[,\s]+", text.strip()) if t]
    result = []
    for tok in tokens:
        if not _TOKEN_RE.fullmatch(tok):
            raise ValueError(f"not an integer: {tok!r}")
        result.append(int(tok))
    return result
