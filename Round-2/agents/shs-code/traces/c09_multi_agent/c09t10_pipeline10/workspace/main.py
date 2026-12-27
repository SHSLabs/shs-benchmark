"""Orchestrator: wire parse -> stats -> format_stats."""

from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text):
    """Run the full pipeline on raw text and return the report string."""
    return format_stats(stats(parse(text)))


if __name__ == "__main__":
    import sys

    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "1, 2, 3 4"
    print(run(text))