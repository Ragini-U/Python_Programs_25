n1=0
n2=1
num=int(input("Enter the limit:"))
if num<1:
    print("Enter positive number")
elif num==1:
    print(n1, end=" ")
elif num==2:
    print(n1, end=" ")
    print(n2, end=" ")
else:
    print(n1, end=" ")
    print(n2, end=" ")
    for i in range(3, num + 1):
        sum = n1 + n2
        print(sum, end=" ")
        n1 = n2
        n2 = sum


