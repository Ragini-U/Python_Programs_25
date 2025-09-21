list1=[1,2,3,4,5,6]
list2=[7,8,9,2,10,5,6]
list3=[]
for i in list1:
    for j in list2:
        if i==j:
            list3.append(i)    #print(i)
print("Common elements are:",list3)
