import re

_TOKEN = re.compile(r"[-+]?\d+")


def parse(text):
    if not text:
        return []
    return [int(match) for match in _TOKEN.findall(text)]