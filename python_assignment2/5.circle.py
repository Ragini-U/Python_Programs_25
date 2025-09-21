from math import pi

class Circle:
    def __init__(self):
        self.radius=""
    def input_radius(self):
        self.radius=int(input("Enter the radius:"))
    def calculate_area(self):
        return pi*self.radius*self.radius
    def calculate_perimeter(self):
        return 2*pi*self.radius

obj1=Circle()
obj1.input_radius()
print("Area=",obj1.calculate_area())
print("Perimeter=",obj1.calculate_perimeter())