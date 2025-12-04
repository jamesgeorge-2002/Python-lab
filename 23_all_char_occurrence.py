# 23. Find the occurrence of all character in a string
string = input("Enter a string: ").lower()

char_count = {}
for char in string:
    if char != ' ':
        char_count[char] = char_count.get(char, 0) + 1

print("Character occurrences:")
for char, count in sorted(char_count.items()):
    print(f"'{char}': {count}")
