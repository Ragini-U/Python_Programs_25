def happy_number(num):
    sum=0
    while num>0:
        rem=num%10
        sum=sum+rem*rem
        num=num//10
    return sum

num=int(input("Enter a number:"))
temp=num
while temp!=1 and temp!=4:
    temp=happy_number(temp)

if temp==1:
    print("Happy Number")
else:
    print("Unhappy Number")