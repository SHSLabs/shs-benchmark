"""Analyzer role: compute count/sum/max/min over a list of ints."""


def stats(nums):
    """Return {'count', 'sum', 'max', 'min'} for a list of ints.

    max/min are None when nums is empty.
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