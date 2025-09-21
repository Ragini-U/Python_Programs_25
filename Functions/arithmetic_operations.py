def addition(x,y):
    return x+y

def subtraction(x,y):
    return x-y

def multiplication(x,y):
    return x*y

def division(x,y):
    return x/y

num1=int(input("Enter first number"))
num2=int(input("Enter second number"))
print("Sum         =",addition(num1,num2))
print("Difference  =",subtraction(num1,num2))
print("Multiplication=",multiplication(num1,num2))
print("Division    =",division(num1,num2))