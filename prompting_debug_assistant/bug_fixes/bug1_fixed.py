def last_n_items(items, n):
    if n <= 0:
        return []
    return items[-n:]


# Test 1: Get the last three items
result = last_n_items([1, 2, 3, 4, 5], 3)
assert result == [3, 4, 5]
print("Test 1 passed!")

# Test 2: Get the last item
assert last_n_items([1, 2, 3, 4, 5], 1) == [5]
print("Test 2 passed!")

# Test 3: Get all items
assert last_n_items([1, 2, 3], 3) == [1, 2, 3]
print("Test 3 passed!")

# Test 4: Handle zero
assert last_n_items([1, 2, 3], 0) == []
print("Test 4 passed!")
