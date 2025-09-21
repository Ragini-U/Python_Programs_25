set1={1,2,3,4,5,6}
set2={10,1,11,12,13,3,4,15,20}
print("Set1 :",set1)
print("Set2 :",set2)
print("Union operation using union() method, Result=",set1.union(set2))
print("Union operation using | operator, Result=",set1|set2)

print("Intersection operation using intersection() method, Result=",set1.intersection(set2))
print("Intersection operation using & operator, Result=",set1&set2)

print("Difference operation using difference() method, Result=",set1.difference(set2))
print("Difference operation using - operator, Result=",set1-set2)

print("Symmetric Difference operation using symmetric_difference() method, Result=",set1.symmetric_difference(set2))
print("Symmetric Difference operation using ^ operator, Result=",set1^set2)
