from collections import Counter


def top_k_frequent(nums: list, k: int) -> list:
    return [num for num,_ in Counter(nums).most_common(k) ]


nums = [1, 1, 1, 2, 2, 3]
k = 2
print(top_k_frequent(nums, k))
