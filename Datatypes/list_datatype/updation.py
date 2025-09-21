mylist=["Anu","Chinnu","Manu","Meera","Hari"]
print(len(mylist))
print("Our list is",mylist)
mylist.append("Achu")
print(mylist)
mylist.extend(["Athira","Arun"])
print(mylist)
mylist.insert(2,"Meenu")
print(mylist)

del mylist[0]
print(mylist)
mylist.remove("Chinnu")
print(mylist)
mylist.pop(5)
print(mylist)
mylist.clear()
print(mylist)
del mylist
#print(mylist)