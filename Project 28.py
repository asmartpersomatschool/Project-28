#Write a Python program to create a class named Circle constructed by a radius and two methods to compute the area and the perimeter of a circle.
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)
    def perimeter(self):
        return 2 * math.pi * self.radius
def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Radius must be a positive number. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numerical value.")
user_radius = get_float_input("Enter the radius of the circle: ")
user_circle = Circle(user_radius)
print(f"\nRadius of the circle: {user_circle.radius}")
print(f"Area of the circle: {user_circle.area():.2f}")
print(f"Perimeter of the circle: {user_circle.perimeter():.2f}")
another_circle = Circle(10)
print(f"\nRadius of the second circle: {another_circle.radius}")
print(f"Area of the second circle: {another_circle.area():.2f}")
print(f"Perimeter of the second circle: {another_circle.perimeter():.2f}")