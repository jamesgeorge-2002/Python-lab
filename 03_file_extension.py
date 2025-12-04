# 3. Accept a file name from user and print extension
filename = input("Enter a file name: ")

if '.' in filename:
    extension = filename.split('.')[-1]
    print(f"File extension: {extension}")
else:
    print("No extension found")
