"""Parser role: extract integers from comma/space separated text."""

import re

_TOKEN_RE = re.compile(r"-?\d+")


def parse(text):
    """Parse text into a list of ints.

    Accepts comma- and/or space-separated numbers (e.g. "1, 2 3,4").
    Non-numeric tokens are ignored. Empty or whitespace-only text -> [].
    """
    if not text:
        return []
    return [int(m) for m in _TOKEN_RE.findall(text)]
