"""Word frequency counter.

Provides ``word_freq(text)`` which returns a dict mapping each lowercase
word in ``text`` to its occurrence count. Words are maximal runs of
letters/digits; any other character (punctuation, whitespace, etc.)
separates words. An empty (or word-free) text yields ``{}``.
"""

import re

_WORD_RE = re.compile(r"[A-Za-z0-9]+")


def word_freq(text):
    """Return a dict of lowercase word counts for ``text``.

    Args:
        text: The input string to analyze.

    Returns:
        dict: Mapping of lowercase word -> count. Empty dict if the text
        contains no words.
    """
    counts = {}
    for word in _WORD_RE.findall(text):
        key = word.lower()
        counts[key] = counts.get(key, 0) + 1
    return counts