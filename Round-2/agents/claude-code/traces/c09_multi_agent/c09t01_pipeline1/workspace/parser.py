import re


def parse(text):
    return [int(token) for token in re.split(r"[,\s]+", text.strip()) if token]