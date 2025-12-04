# 7. Find the squares of N numbers
n = int(input("Enter N: "))
numbers = list(map(int, input(f"Enter {n} numbers separated by space: ").split()))

squares = [num ** 2 for num in numbers]
print(f"Squares: {squares}")
