n=int(input("Enter a number : "))
for i in range(n):
    for j in range(i+1):
        #print in each row
        print("*", end=" ")
    #ending line after each row
    print()