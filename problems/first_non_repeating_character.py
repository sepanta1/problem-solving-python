def letter_counter(word: str) -> dict:
    counter = dict()
    for letter in word:
        if letter in counter:
            counter[letter] += 1
        else:
            counter[letter] = 1
    return counter


def f_non_repeat(word: str) -> int:
    lc = letter_counter(word)
    for index, value in enumerate(word):
        if lc[value] == 1:
            return index
    return -1


print(f_non_repeat("loveleetcode"))
