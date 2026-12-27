"""Parser role: turn raw text into a list of ints."""

import re

_TOKEN_RE = re.compile(r"-?\d+")


def parse(text):
    """Parse comma- and/or space-separated text into a list of ints.

    Empty or whitespace-only text returns [].
    """
    if not text or not text.strip():
        return []
    return [int(tok) for tok in _TOKEN_RE.findall(text)]