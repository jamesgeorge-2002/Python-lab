# 32. Generate all factors of a number using function
def get_factors(num):
    factors = []
    for i in range(1, num + 1):
        if num % i == 0:
            factors.append(i)
    return factors

num = int(input("Enter a number: "))
factors = get_factors(num)
print(f"Factors of {num}: {factors}")
