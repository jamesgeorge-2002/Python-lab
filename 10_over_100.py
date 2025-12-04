# 10. For all values greater 100 store "over" in a given list of integers
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

result = ["over" if num > 100 else num for num in numbers]
print(f"Result: {result}")
