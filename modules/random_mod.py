import random

print(random.randint(10,100))

mylist=['Anu','Aju','Achu','Ammu']
random.shuffle(mylist)
print(mylist)

print(random.choice(mylist))
print(random.choices(mylist,k=2))