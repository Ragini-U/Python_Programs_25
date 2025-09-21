import re

mystr="Hello, my contact number is 9876543210"
numbers=re.findall("\d",mystr)
print(numbers)

space=re.findall("\s",mystr)
print(space)
print("Number of spaces = ",len(space))