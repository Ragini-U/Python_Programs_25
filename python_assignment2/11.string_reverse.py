str=input("Enter a string:")
l=len(str)
revstr=""
for i in range(l-1,-1,-1):
    revstr=revstr+str[i]
print("Reversed string=",revstr)