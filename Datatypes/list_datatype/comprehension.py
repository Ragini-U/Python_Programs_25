mylist=["Diya","Hari","Ammu","Achu","Jithu","Kichu","Anu","Achu"]
newlist=[]
for i in mylist:
    if "a" in i or "A" in i:
        newlist.append(i)
print(newlist)

#using comprehension
list1=["Diya","Hari","Ammu","Achu","Jithu","Kichu","Anu","Achu","Adhi","Nidhi"]
list2=[x for x in list1 if "a" in x or "A" in x]
print(list2)