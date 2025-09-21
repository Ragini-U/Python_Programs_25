n=int(input("Enter a number: "))
if n<0:
    print("Please enter a positive integer")
elif n==0:
    print("You have entered zero")
elif n==1:
    print("1 is a composite number")
else:
    for i in range(2,n):
        if (n%i)==0:
            print("Not a prime number")
            break
    else:
        print("Prime Number")



