import random

mylist=[]
for i in range(100,999):
    if i%5==0:
        mylist.append(i)
print(random.choices(mylist,k=3))
