"""Orchestrator: wire parse -> stats -> format_stats."""

import sys

from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text):
    """Run the full pipeline on text and return the formatted report."""
    return format_stats(stats(parse(text)))


if __name__ == "__main__":
    print(run(" ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""))