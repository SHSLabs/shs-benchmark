"""Deduplicate a list while preserving first-occurrence order.

Handles unhashable elements (lists, dicts, sets) by using equality-based
scanning instead of hashing.
"""

__all__ = ["dedupe"]


def dedupe(lst):
    """Return a new list with duplicates removed, keeping first-occurrence order.

    Works with unhashable elements (e.g. lists, dicts) by comparing with
    ``==`` rather than hashing.
    """
    result = []
    for item in lst:
        if not any(item == seen for seen in result):
            result.append(item)
    return result