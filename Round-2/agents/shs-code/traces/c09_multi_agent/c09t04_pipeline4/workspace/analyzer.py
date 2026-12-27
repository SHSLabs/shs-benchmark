"""Analyzer role: compute count/sum/max/min over a list of numbers."""


def stats(nums):
    """Return {"count", "sum", "max", "min"} for the given numbers.

    Empty input -> {"count": 0, "sum": 0, "max": None, "min": None}.
    """
    nums = list(nums)
    if not nums:
        return {"count": 0, "sum": 0, "max": None, "min": None}
    return {
        "count": len(nums),
        "sum": sum(nums),
        "max": max(nums),
        "min": min(nums),
    }
