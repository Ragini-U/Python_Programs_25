from math import sqrt
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))
r=(b**2)-(4*a*c)
print(r)
if r>0:
    x1=(-b+sqrt(r))/(2*a)
    x2=(-b-sqrt(r))/(2*a)
    print("Two roots are:",x1,"and ",x2)
elif r==0:
    x3=(-b)/(2*a)
    print("Root is",x3)
else:
    print("No roots..")