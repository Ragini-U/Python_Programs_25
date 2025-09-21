import re

Mystring="Introduction to regular expressions in python"
x=re.sub("\s","_",Mystring)
print(x)

y=re.sub("Introduction","Welcome",Mystring)
print(y)