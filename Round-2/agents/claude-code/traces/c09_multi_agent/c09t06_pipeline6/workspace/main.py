import sys

from analyzer import stats
from parser import parse
from reporter import format_stats


def run(text):
    """parse -> stats -> format_stats."""
    return format_stats(stats(parse(text)))


if __name__ == "__main__":
    print(run(sys.stdin.read()))