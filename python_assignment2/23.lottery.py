import random

mylist=[]
while len(mylist) < 100:
    num = random.randint(100000, 999999)
    if num not in mylist:
        mylist.append(num)
print("Lottery Tickets:",mylist)
print("Lottery winners:")
print(random.choices(mylist,k=2))