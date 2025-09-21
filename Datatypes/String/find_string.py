mystr="Welcome to Python Programming.Python is easy and simple to learn"
print(mystr.find('to'))
#print(mystr.find('hai'))    Returns -1 if substring not found
print(mystr.index('to'))
#print(mystr.index('hai'))  Returns valueerror if substring not found
print(mystr.rfind('to'))
#print(mystr.rfind('hai'))  Returns -1 if substring not found
print(mystr.count('to'))
print(mystr.count('do'))