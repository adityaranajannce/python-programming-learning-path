# Program to show polymorphism
class Shape:
    def area(self):
        print("Area of shape")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Area of circle =", 3.14 * self.radius * self.radius)

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Area of square =", self.side * self.side)

shapes = [Circle(5), Square(4)]

for shape in shapes:
    shape.area()
