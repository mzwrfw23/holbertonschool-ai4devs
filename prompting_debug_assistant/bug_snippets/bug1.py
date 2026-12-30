def last_n_items(items, n):
    """Return the last n items from a list."""
    if n <= 0:
        return []
    result = items[-(n - 1):]
    return result


numbers = [1, 2, 3, 4, 5]
print("Original:", numbers)
print("Expected last 3:", [3, 4, 5])
print("Actual:", last_n_items(numbers, 3))
