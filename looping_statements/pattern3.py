rows=int(input("Enter a number : "))
for i in range(1,rows+1):
    for j in range(i):  #range(1,i+1)
        print(j+1, end=" ")  #print(j, end=" ")
    print()