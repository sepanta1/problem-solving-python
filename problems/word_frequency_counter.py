def checker(sentence: str) -> dict:
    sen = sentence.split(" ")
    counts = dict()
    for i in sen:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    return counts


print(checker("python is great and python is fun and python is powerful"))
