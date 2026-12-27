from parser import parse
from analyzer import stats
from reporter import format_stats


def run(text: str) -> str:
    return format_stats(stats(parse(text)))