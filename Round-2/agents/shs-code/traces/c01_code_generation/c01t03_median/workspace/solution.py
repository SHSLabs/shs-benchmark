"""Median of a list of numbers.

Provides:
    median(nums) -> float

Returns the median of ``nums`` as a float. For even-length inputs the
average of the two middle values is returned. Raises ``ValueError``
for an empty list.
"""


def median(nums):
    """Return the median of ``nums`` as a float.

    Args:
        nums: A list (or other iterable) of numbers.

    Returns:
        float: The median value. For odd length, the middle element;
        for even length, the average of the two middle elements.

    Raises:
        ValueError: If ``nums`` is empty.
    """
    if not nums:
        raise ValueError("median requires a non-empty list")

    ordered = sorted(nums)
    n = len(ordered)
    mid = n // 2

    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2.0
