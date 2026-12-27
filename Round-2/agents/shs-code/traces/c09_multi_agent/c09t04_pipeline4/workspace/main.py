"""Orchestrator: wire parse -> stats -> format_stats."""

from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text):
    """Run the full pipeline on text and return the formatted report."""
    nums = parse(text)
    s = stats(nums)
    return format_stats(s)


if __name__ == "__main__":
    import sys

    print(run(" ".join(sys.argv[1:]) if len(sys.argv) > 1 else "1, 2 3, 4"))
