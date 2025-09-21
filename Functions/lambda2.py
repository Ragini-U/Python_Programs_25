num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
sum=lambda a,b:a+b
print("Sum=",sum(num1,num2))

difference=lambda a,b:a-b
print("Difference=",difference(num1,num2))

product=lambda a,b:a*b
print("Product=",product(num1,num2))

division=lambda a,b:a/b
print("Division=",division(num1,num2))