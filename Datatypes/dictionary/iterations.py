emp={
    "Id":101,
    "Name":"Ragi",
    "Age":29,
    "Company":"Luminar",
    "Email":"ragi123@gmail.com"
}

for i in emp:
    print(i)
print("Iterating through keys")
for i in emp.keys():
    print(i)
print("Iterating through values")
for i in emp.values():
    print(i)
print("Iterating through key-value pairs")
for i in emp.items():
    print(i)
    #print(type(i))