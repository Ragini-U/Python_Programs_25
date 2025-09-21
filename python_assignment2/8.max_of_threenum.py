def greater(a,b,c):
    if a>b and a>c:
        print(a,"is greater")
    elif b>c:
        print(b,"is greater")
    else:
        print(c,"is greater")

x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
z=int(input("Enter third number:"))
greater(x,y,z)
