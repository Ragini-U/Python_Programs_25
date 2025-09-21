mystring="Python"
#for i in range(len(mystring)):
    #for j in range(i+1):
        #print(mystring[j],end=" ")
    #print()

x=0
for i in mystring:
    x+=1
    print(mystring[0:x])
for i in mystring:
    x-=1
    print(mystring[0:x])
