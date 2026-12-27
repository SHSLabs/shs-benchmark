class RangeSet:
    """Set of integer ranges [lo, hi] (inclusive).

    Overlapping and adjacent ranges are merged on add, so the internal
    representation is always a sorted list of disjoint, non-adjacent
    intervals.
    """

    def __init__(self):
        self._r = []  # sorted, disjoint, non-adjacent (lo, hi) pairs

    def add(self, lo, hi):
        """Add the inclusive integer range [lo, hi], merging overlaps."""
        if hi < lo:
            raise ValueError("hi must be >= lo")
        self._r.append((lo, hi))
        self._r.sort()
        merged = []
        for a, b in self._r:
            # merge if overlapping or adjacent to the previous interval
            if merged and a <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        self._r = merged

    def contains(self, x):
        """True if x is covered by any stored range."""
        return any(lo <= x <= hi for lo, hi in self._r)

    def size(self):
        """Number of distinct integers covered (overlaps counted once)."""
        return sum(hi - lo + 1 for lo, hi in self._r)

    def __len__(self):
        return self.size()

    def __repr__(self):
        return f"RangeSet({self._r!r})"
