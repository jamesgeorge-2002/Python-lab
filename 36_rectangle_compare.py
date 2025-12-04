# 36. Overload '<' operator to compare the area of 2 rectangles
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
    def __lt__(self, other):
        return self.area() < other.area()
    
    def __str__(self):
        return f"Rectangle({self.length}x{self.width}, area={self.area()})"

l1 = float(input("Enter length of rectangle 1: "))
w1 = float(input("Enter width of rectangle 1: "))
rect1 = Rectangle(l1, w1)

l2 = float(input("Enter length of rectangle 2: "))
w2 = float(input("Enter width of rectangle 2: "))
rect2 = Rectangle(l2, w2)

print(f"Rectangle 1: {rect1}")
print(f"Rectangle 2: {rect2}")
print(f"Rectangle 1 < Rectangle 2: {rect1 < rect2}")
