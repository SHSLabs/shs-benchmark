from analyzer import stats
from parser import parse
from reporter import format_stats


def run(text):
    return format_stats(stats(parse(text)))