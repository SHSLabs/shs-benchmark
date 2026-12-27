import re


def parse(text):
    return [int(tok) for tok in re.split(r"[,\s]+", text.strip()) if tok]