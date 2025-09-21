phy=float(input("Enter the marks for physics"))
chem=float(input("Enter the marks for chemistry"))
bio=float(input("Enter the marks for biology"))
comp=float(input("Enter the marks for computer"))
mat=float(input("Enter the marks for maths"))
total_marks=phy+chem+bio+comp+mat
print("Total Marks : ",total_marks)
percent=(total_marks/500)*100
print("Percentage : ",percent,"%")
if percent>=90:
    print("Grade : A")
elif percent>=80 :
    print("Grade : B")
elif percent>=70 :
    print("Grade : C")
elif percent >=60 :
    print("Grade : D")
else:
    print("Failed")