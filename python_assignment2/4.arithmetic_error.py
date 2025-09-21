try:
    x=float(input("Enter first number:"))
    y=float(input("Enter second number:"))
    print(x/y)
except ArithmeticError:
    print("Arithmetic error has occured..")