# 28. Generate a list of four digit number, all digits are even and perfect square
four_digit_list = []

for num in range(1000, 10000):
    # Check if all digits are even
    if all(int(digit) % 2 == 0 for digit in str(num)):
        # Check if it's a perfect square
        sqrt = int(num ** 0.5)
        if sqrt * sqrt == num:
            four_digit_list.append(num)

print(f"Four-digit numbers with all even digits that are perfect squares: {four_digit_list}")
