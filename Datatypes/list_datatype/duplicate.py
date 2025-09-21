my_array=[1,2,3,4,5,11,12,13,20,21,1,5,3,11,1,3]
dup=[]
for i in range(len(my_array)):
    for j in range(i+1,len(my_array)):
        if my_array[i]==my_array[j] and my_array[i] not in dup:
            dup.append(my_array[i])
print("Duplicate elements are",dup)