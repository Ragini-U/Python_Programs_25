class Patient:
    def __init__(self):
        self.id=""
        self.Name=""
        self.Age=""
        self.Place=""
        self.Contact_num=""
    def patient_details(self):
        print("Enter your details..")
        self.id=int(input("Enter ID:"))
        self.Name=input("Enter Name:")
        self.Age=int(input("Enter Age:"))
        self.Place=input("Enter Place:")
        self.Contact_num=int(input("Enter Contact Number:"))
    def display_details(self):
        print("**********PATIENT DETAILS**********")
        print("Patient ID     :",self.id)
        print("Patient Name   :",self.Name)
        print("Age            :",self.Age)
        print("Location       :",self.Place)
        print("Contact Number :",self.Contact_num)

obj1=Patient()
obj1.patient_details()
obj1.display_details()