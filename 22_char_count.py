# 22. Count the number of characters in a string
string = input("Enter a string: ")

char_count = len(string)
print(f"Total characters: {char_count}")
print(f"Characters (excluding spaces): {len(string.replace(' ', ''))}")
