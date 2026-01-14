def rectangle(length, width):
    return length * width

length = int(input("Enter the length of the rectangle: "))
width = int(input("Enter the width of the rectangle: "))

area = rectangle(length, width)
print("The area of the rectangle is:", area)

def circle(radius):
    import math
    return math.pi * radius * radius

radius = int(input("Enter the radius of the circle: "))

area = circle(radius)
print("The area of the circle is:", area)

def triangle(base, height):
    return 0.5 * base * height

base = int(input("Enter the base of the triangle: "))
height = int(input("Enter the height of the triangle: "))

area = triangle(base, height)
print("The area of the triangle is:", area)