"""Wiring: parse -> stats -> format_stats."""

import sys

from analyzer import stats
from parser import parse
from reporter import format_stats


def run(text):
    """Run the full pipeline on raw text and return the report line."""
    nums = parse(text)
    s = stats(nums)
    return format_stats(s)


if __name__ == "__main__":
    print(run(" ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""))