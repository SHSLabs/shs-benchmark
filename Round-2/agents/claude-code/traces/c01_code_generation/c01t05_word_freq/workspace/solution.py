import re
from collections import Counter


def word_freq(text):
    return dict(Counter(re.findall(r"[A-Za-z0-9]+", text.lower())))