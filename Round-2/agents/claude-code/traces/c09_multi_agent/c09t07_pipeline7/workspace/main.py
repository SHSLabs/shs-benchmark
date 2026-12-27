import sys

from analyzer import stats
from parser import parse
from reporter import format_stats


def run(text):
    return format_stats(stats(parse(text)))


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print(run(text))