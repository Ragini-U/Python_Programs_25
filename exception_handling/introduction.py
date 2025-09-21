try:
    x=int(input("Enter first number:"))
    y=int(input("Enter second number:"))
    print(x/y)
except ZeroDivisionError:
    print("There is an error occured, Division by zero!!")
except ValueError:
    print("Please check the value")