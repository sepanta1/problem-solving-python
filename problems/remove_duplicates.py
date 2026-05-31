def remove_duplicates(nums: list) -> list:
    seen = dict()
    for i in nums:
        if i not in seen:
            seen[i] = True
    return list(seen.keys())


lst = [1, 2, 2, 3, 1, 4]
print(remove_duplicates(lst))
