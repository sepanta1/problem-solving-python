def checker(word: str) -> bool:
    word = word.lower()
    word = word.replace(" ", "")
    for i in range(len(word) // 2):
        if word[i] != word[-(i + 1)]:
            return False
    return True


print(checker("RaceCar"))
print(checker("A man a plan a canal Panama"))
print(checker("hello"))
