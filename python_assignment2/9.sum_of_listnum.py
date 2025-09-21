def sum_of_num(mylist):
    sum=0
    for i in mylist:
        sum+=i
    return sum

n=int(input("Enter the number of elements:"))
mylist=[]
print("Enter the elements:")
for i in range(n):
    item=int(input())
    mylist.append(item)
print("Sum=",sum_of_num(mylist))