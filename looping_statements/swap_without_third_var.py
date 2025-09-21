a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print("Before swapping, value of a=",a)
print("Before swapping, value of b=",b)
a=a+b  #a=a-b
b=a-b  #b=a+b
a=a-b  #a=b-a
print("After swapping, value of a=",a)
print("After swapping, value of b=",b)