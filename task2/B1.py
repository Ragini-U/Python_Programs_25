def spy_number(num):
    sum=0
    power=1
    temp=num
    while temp>0:
        digit=temp%10
        sum+=digit
        power*=digit
        temp//=10
    return sum==power

num1=int(input("Enter a number:"))
if spy_number(num1):
    print("It is a spy number")
else:
    print("It is not a spy number")