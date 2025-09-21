class Calculator:
    def __init__(self):
        self.num1=""
        self.num2=""
    def input_num(self):
        self.num1=int(input("Enter first number:"))
        self.num2=int(input("Enter second number:"))
    def addition(self):
        return self.num1+self.num2
    def subtraction(self):
        return self.num1-self.num2
    def multiplication(self):
        return self.num1*self.num2
    def division(self):
        return self.num1/self.num2

obj1=Calculator()
obj1.input_num()
print("Sum  :",obj1.addition())
print("Difference  :",obj1.subtraction())
print("Product :",obj1.multiplication())
print("Division  :",obj1.division())