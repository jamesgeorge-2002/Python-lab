# 9. Count the occurrence of a particular word in a string
string = input("Enter a string: ").lower()
word = input("Enter word to count: ").lower()

count = string.count(word)
print(f"'{word}' occurs {count} time(s) in the string")
