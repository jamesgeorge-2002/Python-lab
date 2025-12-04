# 24. Add 'ing' at the end of given string, if already ends with 'ing' then add 'ly'
string = input("Enter a string: ")

if string.endswith('ing'):
    result = string + 'ly'
else:
    result = string + 'ing'

print(f"Original: {string}")
print(f"Modified: {result}")
