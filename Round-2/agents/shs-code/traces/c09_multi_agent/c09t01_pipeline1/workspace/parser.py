"""Parser role: turn raw text into a list of ints."""

import re

_TOKEN_RE = re.compile(r"[+-]?\d+")


def parse(text):
    """Parse comma/space separated text into a list of ints.

    Empty or blank text returns [].
    """
    if not text:
        return []
    return [int(tok) for tok in _TOKEN_RE.findall(text)]