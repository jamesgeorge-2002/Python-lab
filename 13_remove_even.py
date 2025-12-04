# 13. Form a list of integers create a list removing even numbers
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

odd_numbers = [num for num in numbers if num % 2 != 0]
print(f"Original: {numbers}")
print(f"Odd numbers only: {odd_numbers}")
