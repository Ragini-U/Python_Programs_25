try:
    x=int(input("Enter first number:"))
    y=int(input("Enter second number:"))
    print(x/y)
except ZeroDivisionError:
    print("Division by zero error has occured..")