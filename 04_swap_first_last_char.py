# 4. First and last character exchange in a string
string = input("Enter a string: ")

if len(string) <= 1:
    print(string)
else:
    swapped = string[-1] + string[1:-1] + string[0]
    print(f"Original: {string}")
    print(f"Swapped: {swapped}")
