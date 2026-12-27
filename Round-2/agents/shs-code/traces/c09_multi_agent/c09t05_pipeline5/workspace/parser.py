"""Parser role: turn raw text into a clean list of integers."""

import re

_TOKEN_RE = re.compile(r"-?\d+")


def parse(text):
    """Parse comma/space separated text into a list of ints.

    Empty (or number-free) text returns [].
    """
    if not text:
        return []
    return [int(tok) for tok in _TOKEN_RE.findall(text)]