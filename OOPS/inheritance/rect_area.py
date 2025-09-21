class Rectangle:
    def __init__(self):
        self.length=""
        self.breadth=""
    def input_rectangle(self):
        self.length=int(input("Enter the length"))
        self.breadth=int(input("Enter the breadth"))
    def calculate_area(self):
        area= self.length*self.breadth
        print("Area of Rectangle=",area)

obj=Rectangle()
obj.input_rectangle()
obj.calculate_area()