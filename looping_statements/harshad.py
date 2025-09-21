num=int(input("Enter a number:"))
sum=0
temp=num
while num>0:
    digits=num%10
    sum+=digits
    num=num//10
if temp%sum ==0:
    print(temp,"is Harshad number")
else:
    print(temp, "is not Harshad number")