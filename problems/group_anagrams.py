from collections import Counter


def letter_counter(word: str) -> dict:

    return dict(Counter(word))


def is_anagram(s: str, t: str) -> bool:
    if len(s)!=len(t):
        return False
    return letter_counter(s) == letter_counter(t)

def group_anagrams(strs: list) -> list:
    lst=[]
    for i in strs:
        for j in range((len(strs)-1)):
            if is_anagram(i,j):
                lst.append(i,j)

