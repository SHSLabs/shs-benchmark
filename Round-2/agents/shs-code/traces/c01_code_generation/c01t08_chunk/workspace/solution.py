"""Chunking utility.

Provides ``chunk(lst, size)`` which splits a list into sublists of length
``size`` (the last sublist may be shorter). Importing this module has no
side effects.
"""


def chunk(lst, size):
    """Split ``lst`` into sublists of length ``size``.

    Args:
        lst: The list to split.
        size: Positive length of each sublist.

    Returns:
        A list of sublists; the final sublist may be shorter than ``size``.
        An empty input list yields ``[]``.

    Raises:
        ValueError: If ``size`` is less than 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    return [lst[i:i + size] for i in range(0, len(lst), size)]