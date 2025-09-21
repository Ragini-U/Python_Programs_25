lower=int(input("Enter lower limit:"))
upper=int(input("Enter upper limit:"))
for i in range(lower,upper+1):
    sum=0
    temp=i
    while i>0:
        rem=i%10
        sum+=rem
        i=i//10
    if temp%sum==0:
        print(temp,"is a Harshad number")
