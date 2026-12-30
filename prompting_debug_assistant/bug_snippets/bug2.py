def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    return average


values = [10, 20, 30]
print("Average:", calculate_average(values))

empty_values = []
print("Empty average:", calculate_average(empty_values))
