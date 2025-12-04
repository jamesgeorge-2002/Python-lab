# 14. Check whether the list are same length, same sum, any value occur in both
list1 = list(map(int, input("Enter first list (space separated): ").split()))
list2 = list(map(int, input("Enter second list (space separated): ").split()))

print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Same length: {len(list1) == len(list2)}")
print(f"Same sum: {sum(list1) == sum(list2)}")

common = set(list1) & set(list2)
print(f"Common values: {common if common else 'None'}")
