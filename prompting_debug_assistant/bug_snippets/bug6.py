def count_words(words):
    """Count how many times each word appears."""
    counts = {}

    for word in words:
        counts[word] += 1

    return counts


words = ["apple", "banana", "apple", "orange"]
result = count_words(words)
print("Word counts:", result)
