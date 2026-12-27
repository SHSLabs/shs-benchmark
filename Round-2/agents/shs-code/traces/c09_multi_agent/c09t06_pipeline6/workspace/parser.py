"""Parser role: turn raw text into a list of integers."""

import re

_TOKEN_RE = re.compile(r"-?\d+")


def parse(text):
    """Parse comma- and/or space-separated text into a list of ints.

    Empty or whitespace-only text returns [].
    Non-numeric tokens are ignored.
    """
    if not text:
        return []
    return [int(m) for m in _TOKEN_RE.findall(text)]