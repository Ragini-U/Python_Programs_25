str=input("Enter a string")
sum=0
i=0
while True:
    try:
        print(str[i],end="")
        sum+=1
    except IndexError:
        break
    i += 1
print()
print("Length of string=",sum)
