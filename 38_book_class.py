# 38. Use base class constructor and method overriding to display a book detail
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")

class ProgrammingBook(Book):
    def __init__(self, title, author, year, language):
        super().__init__(title, author, year)
        self.language = language
    
    def display(self):
        super().display()
        print(f"Programming Language: {self.language}")

title = input("Enter book title: ")
author = input("Enter author name: ")
year = int(input("Enter publication year: "))
language = input("Enter programming language: ")

book = ProgrammingBook(title, author, year, language)
book.display()
