# 33. Lambda function to find area of square, rectangle, triangle
square_area = lambda side: side ** 2
rectangle_area = lambda length, width: length * width
triangle_area = lambda base, height: 0.5 * base * height

print("Square area:", square_area(5))
print("Rectangle area:", rectangle_area(5, 10))
print("Triangle area:", triangle_area(5, 10))
