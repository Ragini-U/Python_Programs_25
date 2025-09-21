num=int(input("Enter a number:"))
arm=0
temp=num
while num>0:
    rem=num%10
    arm+=(rem**3)
    num=num//10
if arm==temp:
    print(temp,"is armstrong")
else:
    print(temp,"is not armstrong")