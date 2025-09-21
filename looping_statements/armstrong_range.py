lower=int(input("Enter lower limit:"))
upper=int(input("Enter upper limit:"))
for num in range(lower,upper+1):
    temp=num
    arm=0
    while num>0:
        digit=num%10
        arm+=(digit**3)
        num=num//10
    if arm==temp:
        print(temp,"is armstrong")