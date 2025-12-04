# 21. Generate Fibonacci series of N numbers
n = int(input("Enter N: "))

a, b = 0, 1
fib_series = []

for _ in range(n):
    fib_series.append(a)
    a, b = b, a + b

print(f"Fibonacci series of {n} numbers: {fib_series}")
