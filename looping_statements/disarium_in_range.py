def calculate_length(n):
    length=0
    while n>0:
        length+=1
        n=n//10
    return length

lower=int(input("Enter lower limit:"))
upper=int(input("Enter upper limit:"))
for i in range(lower,upper+1):
    l=calculate_length(i)
    sum=0
    temp=i
    while i>0:
        digit=i%10
        sum+=digit**l
        i=i//10
    if sum==temp:
        print(temp,"is a disarium number")
