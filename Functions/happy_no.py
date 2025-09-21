num=int(input("Enter a number:"))
while num>0:
    sum = 0
    while num>0:
        rem=num%10
        sum=sum+rem**2
        num=num//10
    if sum==1 or sum==4:
        break
    else:
        num=sum
if sum==1:
    print("Number is Happy")
else:
    print("Number is not Happy")
