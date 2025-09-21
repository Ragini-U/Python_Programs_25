start_val=int(input("Enter starting value : "))
end_val=int(input("Enter ending value : "))
for x in range(start_val,end_val+1):
    if x>1:
        for i in range(2,x):
            if (x%i)==0:
             break
        else:
            print(x,"is prime")
