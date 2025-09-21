list1 = ["apple", "mango", "orange", "grapes"]
list2 = [100, 200]
result = {}

for i in range(len(list1)):
    if i < len(list2):
        result[list1[i]] = [list1[i]] * list2[i]   # repeat based on list2 value
    else:
        result[list1[i]] = [list1[i]] * (i + len(list2) + 1)  # repeat based on formula

print(result)