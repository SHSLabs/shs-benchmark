def dedupe(lst):
    """Return lst's elements with duplicates removed, keeping first-occurrence order."""
    seen = set()
    unhashable = []
    result = []
    for item in lst:
        try:
            if item in seen:
                continue
            seen.add(item)
        except TypeError:
            if any(item == other for other in unhashable):
                continue
            unhashable.append(item)
        result.append(item)
    return result