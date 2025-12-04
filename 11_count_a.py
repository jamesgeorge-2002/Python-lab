# 11. Count the occurrence of 'a' within the list
items = input("Enter items separated by space: ").split()

count = sum(item.lower().count('a') for item in items)
print(f"Occurrences of 'a': {count}")
