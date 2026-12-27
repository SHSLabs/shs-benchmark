def stats(nums):
    nums = list(nums)
    return {
        "count": len(nums),
        "sum": sum(nums),
        "max": max(nums) if nums else None,
        "min": min(nums) if nums else None,
    }