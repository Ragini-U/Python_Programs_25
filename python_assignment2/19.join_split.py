str1="Python is simple and easy to learn"
list1=[]
j=0
print("Split string:")
for i in range(0,len(str1)):
    if str1[i]==" " or i==(len(str1)-1):
        print(str1[j:i+1])
        list1.append(str1[j:i+1])
        j=i+1

joined_str=""
for i in list1:
    joined_str+=i
print("Joined string is:",joined_str)