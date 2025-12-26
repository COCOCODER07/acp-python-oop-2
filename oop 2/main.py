import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * self.radius ** 2

r = float(input("Enter the radius of the circle: "))
circle = Circle(r)

print("Circumference:", circle.circumference())
print("Area:", circle.area())