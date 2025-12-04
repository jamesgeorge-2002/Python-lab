# 29. Sort dictionary in ascending and descending order
dict_input = {}
n = int(input("Enter number of key-value pairs: "))

for _ in range(n):
    key = input("Enter key: ")
    value = int(input(f"Enter value for {key}: "))
    dict_input[key] = value

print(f"Original dictionary: {dict_input}")
print(f"Sorted in ascending order: {dict(sorted(dict_input.items(), key=lambda x: x[1]))}")
print(f"Sorted in descending order: {dict(sorted(dict_input.items(), key=lambda x: x[1], reverse=True))}")
