emp={
    "Id":101,
    "Name":"Ragi",
    "Age":29,
    "Company":"Luminar",
    "Email":"ragi123@gmail.com"
}
print(emp)
print("Employee Id  :",emp["Id"])
print("Employee Name:",emp["Name"])
print("Employee Age :",emp["Age"])
print("Company Name :",emp["Company"])
print("Employee Mail:",emp["Email"])

emp["Age"]=30
print("Employee Age :",emp["Age"])

emp["Salary"]=18000
print("Employee Salary:",emp["Salary"])

del emp["Age"]
print(emp)