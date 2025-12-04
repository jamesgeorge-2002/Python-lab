# 16. Create a single string space from two string by swapping char at position 1
string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

# Swap character at position 1 (index 1)
if len(string1) > 1 and len(string2) > 1:
    new_string1 = string1[0] + string2[1] + string1[2:]
    new_string2 = string2[0] + string1[1] + string2[2:]
    result = new_string1 + " " + new_string2
    print(f"Original: {string1} {string2}")
    print(f"After swapping position 1: {result}")
else:
    print("Both strings must have at least 2 characters")
