import re

_TOKEN = re.compile(r"-?\d+")


def parse(text):
    return [int(match) for match in _TOKEN.findall(text or "")]