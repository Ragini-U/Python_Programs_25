def addition(x,y):
    return x+y

n1=int(input("Enter first no: "))
n2=int(input("Enter second no: "))
print("Sum= ",addition(n1,n2))

#using lambda

sum=lambda a,b,c:a+b+c
print("Using lambda, Sum= ",sum(n1,n2,5))
