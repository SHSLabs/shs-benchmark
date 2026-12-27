"""Parser role: turn raw text into a list of ints."""

import re


def parse(text):
    """Parse comma- and/or space-separated text into a list of ints.

    Empty or blank input returns [].
    """
    if not text:
        return []
    return [int(tok) for tok in re.split(r"[,\s]+", text.strip()) if tok]