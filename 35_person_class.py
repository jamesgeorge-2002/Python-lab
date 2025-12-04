# 35. Create class with attribute name, age display name, age of particular person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

name = input("Enter name: ")
age = int(input("Enter age: "))

person = Person(name, age)
person.display()
