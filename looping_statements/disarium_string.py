num=int(input("Enter a number"))
str1=str(num)
length=len(str1)
sum=0
for i in range(length-1,-1,-1):
    n=int(str1[i])
    sum+=n**length
    length-=1
if sum==num:
    print("Disarium Number")
else:
    print("Not Disarium Number")

