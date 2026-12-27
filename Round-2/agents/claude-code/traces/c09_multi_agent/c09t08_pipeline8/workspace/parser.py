import re

_TOKEN = re.compile(r"[+-]?\d+")


def parse(text):
    if not text or not text.strip():
        return []
    return [int(token) for token in _TOKEN.findall(text)]