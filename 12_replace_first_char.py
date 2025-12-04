# 12. input a string where all occurrence of first character replaced with '$'
string = input("Enter a string: ")

if len(string) > 0:
    first_char = string[0]
    result = string.replace(first_char, '$')
    print(f"Original: {string}")
    print(f"Modified: {result}")
