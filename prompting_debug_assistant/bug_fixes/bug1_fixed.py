def last_n_items(items, n):
    return items[-n:]


result = last_n_items([1, 2, 3, 4, 5], 3)
print("Bug 1:", result)
assert result == [3, 4, 5]
print("Bug 1 passed!")
