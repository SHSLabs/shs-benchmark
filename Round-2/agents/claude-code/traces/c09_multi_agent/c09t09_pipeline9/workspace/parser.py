import re


def parse(text: str) -> list[int]:
    tokens = re.split(r'[,\s]+', text.strip())
    return [int(t) for t in tokens if t]