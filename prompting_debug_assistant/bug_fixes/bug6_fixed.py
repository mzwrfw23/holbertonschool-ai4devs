def count_words(words):
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return counts


words = ["apple", "banana", "apple", "orange"]
result = count_words(words)

print("Word counts:", result)

assert result == {
    "apple": 2,
    "banana": 1,
    "orange": 1
}

print("Test passed!")
