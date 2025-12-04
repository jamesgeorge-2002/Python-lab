# 25. Accept a list of words and return the length of longest word
words_input = input("Enter words separated by space: ")
words = words_input.split()

if words:
    longest_word = max(words, key=len)
    print(f"Longest word: '{longest_word}' with length {len(longest_word)}")
