def shape(m): return (len(m), len(m[0]) if m else 0)


def transpose(m):
    """Return the transpose of a rectangular matrix (list of lists).

    An empty matrix returns [].
    """
    if not m:
        return []
    return [list(row) for row in zip(*m)]
