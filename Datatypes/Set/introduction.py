set1={"Anu","Aju","Ammu","Achu","Jithu","Kichu","Anu","Achu"}
print(type(set1))
print(set1)
#updating sets
#using add() insert in sets
set1.add("Rahul")
print(set1)
#using update() insert in sets
set1.update(["Unni","Malu"])
print(set1)
#using remove() to remove elements
set1.remove("Malu")
print(set1)
#using discard() to remove elements
set1.discard("Unni")
print(set1)
set1.remove("Rahul")
print(set1)