array1=[1,5,2,10,95,30,55]
large=array1[0]
for i in range(len(array1)):   #for i in array1
    if array1[i]>large:         #if i>large
        large=array1[i]         #large=i
print("Largest element is",large)