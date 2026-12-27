"""Orchestration: wire parser -> analyzer -> reporter."""

from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text):
    """Run the full pipeline on raw text and return the report string."""
    nums = parse(text)
    s = stats(nums)
    return format_stats(s)


if __name__ == "__main__":
    print(run("1, 2, 3, 4"))
    print(run(""))
