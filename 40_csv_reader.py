# 40. Read each row from a CSV file and print the list of string
import csv

filename = input("Enter CSV filename: ")

try:
    with open(filename, 'r') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            print(row)
except FileNotFoundError:
    print(f"File '{filename}' not found")
