# 6. Positive list of numbers from a given list of integers
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

positive_numbers = [num for num in numbers if num > 0]
print(f"Positive numbers: {positive_numbers}")
