# 34. Find area and perimeter of figures by importing packages
import math

# Circle
radius = float(input("Enter radius of circle: "))
circle_area = math.pi * radius ** 2
circle_perimeter = 2 * math.pi * radius
print(f"Circle - Area: {circle_area:.2f}, Perimeter: {circle_perimeter:.2f}")

# Rectangle
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
rect_area = length * width
rect_perimeter = 2 * (length + width)
print(f"Rectangle - Area: {rect_area:.2f}, Perimeter: {rect_perimeter:.2f}")

# Triangle
a = float(input("Enter side a of triangle: "))
b = float(input("Enter side b of triangle: "))
c = float(input("Enter side c of triangle: "))
s = (a + b + c) / 2
tri_area = math.sqrt(s * (s - a) * (s - b) * (s - c))
tri_perimeter = a + b + c
print(f"Triangle - Area: {tri_area:.2f}, Perimeter: {tri_perimeter:.2f}")
