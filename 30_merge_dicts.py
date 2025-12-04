# 30. Merge two dictionaries
dict1 = {}
dict2 = {}

n1 = int(input("Enter number of items for dictionary 1: "))
for _ in range(n1):
    key = input("Enter key: ")
    value = int(input(f"Enter value for {key}: "))
    dict1[key] = value

n2 = int(input("Enter number of items for dictionary 2: "))
for _ in range(n2):
    key = input("Enter key: ")
    value = int(input(f"Enter value for {key}: "))
    dict2[key] = value

merged = {**dict1, **dict2}
print(f"Dictionary 1: {dict1}")
print(f"Dictionary 2: {dict2}")
print(f"Merged dictionary: {merged}")
