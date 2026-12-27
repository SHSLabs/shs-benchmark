"""Orchestration: wire parser -> analyzer -> reporter."""

from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text: str) -> str:
    """Parse text, compute stats, and return the formatted report string."""
    nums = parse(text)
    s = stats(nums)
    return format_stats(s)


if __name__ == "__main__":
    import sys

    print(run(" ".join(sys.argv[1:]) if len(sys.argv) > 1 else "1, 2, 3"))
