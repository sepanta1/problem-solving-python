def contains_duplicate(nums: list) -> bool:
    counts = dict()
    for item in nums:
        if item in counts:
            return True
        else:
            counts[item] = 1
    return False


# def contains_duplicate(nums: list) -> bool:
#     return len(nums) != len(set(nums))
