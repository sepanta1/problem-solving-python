def letter_counter(word: str) -> dict:
    counts = {}
    for letter in word:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    return counts


def is_anagram(s: str, t: str) -> bool:
    return letter_counter(s) == letter_counter(t)
