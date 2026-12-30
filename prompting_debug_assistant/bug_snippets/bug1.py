def last_n_items(items, n):
    if n <= 0:
        return []
    return items[-(n - 1):]

print(last_n_items([1, 2, 3, 4, 5], 3))
