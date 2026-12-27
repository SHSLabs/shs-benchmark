def stats(nums):
    if not nums:
        return {"count": 0, "sum": 0, "max": None, "min": None}
    return {
        "count": len(nums),
        "sum": sum(nums),
        "max": max(nums),
        "min": min(nums),
    }