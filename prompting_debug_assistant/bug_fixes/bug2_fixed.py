def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate average of an empty list")
    return sum(numbers) / len(numbers)


assert calculate_average([10, 20, 30]) == 20

try:
    calculate_average([])
except ValueError:
    print("Bug 2 empty-list test passed!")

print("Bug 2 passed!")
