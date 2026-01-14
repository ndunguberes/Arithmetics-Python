def circle(radius):
    import math
    return 2 * math.pi * radius
radius = int(input("Enter the radius of the circle: "))
print("The circumference of the circle is:", circle(radius))

def rectangle(length, width):
    return length * width * 2
length = int(input("Enter the length of the rectangle: "))
width = int(input("Enter the width of the rectangle: "))
print("The perimeter of the rectangle is:", rectangle(length, width))

def triangle(side1, side2, side3):
    return side1 + side2 + side3
side1 = int(input("Enter the length of side 1 of the triangle: "))
side2 = int(input("Enter the length of side 2 of the triangle: "))
side3 = int(input("Enter the length of side 3 of the triangle: "))
print("The perimeter of the triangle is:", triangle(side1, side2, side3))

def square(side):
    return side * 4
side = int(input("Enter the length of the side of the square: "))
print("The perimeter of the square is:", square(side))

def right_triangle(leg1, leg2):
    import math
    hypotenuse = math.sqrt(leg1**2 + leg2**2)
    return leg1 + leg2 + hypotenuse
leg1 = int(input("Enter the length of leg 1 of the right triangle: "))
leg2 = int(input("Enter the length of leg 2 of the right triangle: "))
print("The perimeter of the right triangle is:", right_triangle(leg1, leg2))