num=int(input("Enter a number: "))

sum=0
for i in str(num):
    sum+=int(i)
print("Sum=",sum)
if num%sum==0:
    print(num, "is Harshad number")
else:
    print(num, "is not Harshad number")
