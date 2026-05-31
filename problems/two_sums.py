def two_sum(nums: list, target: int) -> list:
    seen = {}
    for index, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return [seen[needed], index]
        seen[value] = index


print(two_sum([2, 7, 11, 15], 9))
