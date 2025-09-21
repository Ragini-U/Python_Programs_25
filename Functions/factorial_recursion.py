def fact_rec(n):
    if n==1:
        print(n)
        return n
    else:
        print(n,"*",end="")
        return n*fact_rec(n-1)

num=int(input("Enter a number:"))
print("Factorial =",fact_rec(num))