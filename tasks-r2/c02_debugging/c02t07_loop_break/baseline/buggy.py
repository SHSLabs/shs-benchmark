def first_negative(nums):
    for n in nums:
        if n < 0:
            result = n
    return result
