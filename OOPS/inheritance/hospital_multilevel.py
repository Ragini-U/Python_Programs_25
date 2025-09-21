class Hospital:
    def __init__(self):
        self.Hos_name=""
        self.Location=""
        self.Phone=""
    def hospital_data(self):
        print("Enter Hospital Details......")
        self.Hos_name = input("Enter Hospital Name")
        self.Location = input("Enter Hospital Location")
        self.Phone = int(input("Enter Hospital Contact Number"))
    def display_hospital(self):
        print("_____HOSPITAL DETAILS_____")
        print("Hospital Name  :",self.Hos_name)
        print("Hospital Location  :",self.Location)
        print("Hospital Contact  :",self.Phone)

class Department(Hospital):
    def __init__(self):
        super().__init__()
        self.dept_id=""
        self.dept_name=""
        self.hod=""
    def dept_data(self):
        self.hospital_data()
        print("Enter Department Details......")
        self.dept_id = int(input("Enter Department ID"))
        self.dept_name = input("Enter Department Name")
        self.hod = input("Enter HOD Name")
    def display_dept(self):
        print("_____DEPARTMENT DETAILS_____")
        print("Department ID  :", self.dept_id)
        print("Department Name  :", self.dept_name)
        print("HOD Name  :", self.hod)
        self.display_hospital()

class Patient(Department):
    def __init__(self):
        super().__init__()
        self.P_name=""
        self.age=""
        self.illness=""
        self.mobile=""
        self.place=""
    def patient_data(self):
        self.dept_data()
        print("Enter Patient Details......")
        self.P_name = input("Enter Patient Name")
        self.age = int(input("Enter Patient age"))
        self.illness = input("Enter Patient illness")
        self.mobile = int(input("Enter Patient Contact"))
        self.place = input("Enter Patient Place")
    def display_patient(self):
        print("_____PATIENT DETAILS_____")
        print("Patient Name  :", self.P_name)
        print("Patient Age  :", self.age)
        print("Patient Illness  :", self.illness)
        print("Patient Contact  :", self.mobile)
        print("Patient Place  :", self.place)
        self.display_dept()

p1=Patient()
p1.patient_data()
p1.display_patient()