def max_words(sentences: list) -> int:

    return max(len(item.spilt()) for item in sentences)
