from analyzer import stats
from parser import parse
from reporter import format_stats


def run(text):
    return format_stats(stats(parse(text)))


if __name__ == "__main__":
    for sample in ("1, 2 3, 4", "", "  ", "-5, 0, 7"):
        print(repr(sample), "->", run(sample))