num=int(input("Enter a number"))
temp=num
sum=0
numstr=str(num)
length=len(numstr)
for i in numstr:
    digit=num%10
    sum=sum+digit**length
    length-=1
    num=num//10
if temp==sum:
    print("Number is Disarium Number")
else:
    print("Number is not Disarium Number")