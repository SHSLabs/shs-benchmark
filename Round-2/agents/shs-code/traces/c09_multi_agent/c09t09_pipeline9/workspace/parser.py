"""Parser role: turn raw text into a list of integers."""

import re

_TOKEN_RE = re.compile(r"-?\d+")


def parse(text: str) -> list:
    """Extract integers from comma- and/or space-separated text.

    Non-numeric noise is ignored. Empty or blank input returns [].
    """
    if not text:
        return []
    return [int(tok) for tok in _TOKEN_RE.findall(text)]
