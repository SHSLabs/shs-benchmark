import re

_TOKEN = re.compile(r"[+-]?\d+")


def parse(text):
    """Split comma/space separated text into a list of ints."""
    if not text or not text.strip():
        return []

    tokens = [t for t in re.split(r"[,\s]+", text.strip()) if t]
    numbers = []
    for token in tokens:
        if not _TOKEN.fullmatch(token):
            raise ValueError(f"not an integer: {token!r}")
        numbers.append(int(token))
    return numbers