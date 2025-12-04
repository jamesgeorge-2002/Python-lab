# 8. Form a list of vowels selected from a given word
word = input("Enter a word: ").lower()

vowels = [char for char in word if char in 'aeiou']
print(f"Vowels in '{word}': {vowels}")
