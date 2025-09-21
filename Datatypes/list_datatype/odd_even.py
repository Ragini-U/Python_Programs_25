array1=[11,5,2,10,25,30,55]
odd=[]
even=[]
print("Odd position")
for i in range(1,len(array1),2):
    odd.append(array1[i])
print(odd)
print("Even position")
for i in range(0,len(array1),2):
    even.append(array1[i])
print(even)