def calculate_length(n):
    length=0
    while n!=0:
        length+=1
        n=n//10
    return length

num=int(input("Enter a number:"))
x=calculate_length(num)
temp=num
sum=0
while num>0:
    rem=num%10
    sum=sum+rem**x
    num=num//10
    x=x-1
if temp==sum:
    print("Diasariun Number")
else:
    print("Not Diasarium number")