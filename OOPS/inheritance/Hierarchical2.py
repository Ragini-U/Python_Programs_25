class Vehicle:
    def __init__(self):
        self.brand=""
        self.model=""
        self.color=""
        self.year=""
    def vehicle_data(self):
        self.brand = input("Enter the Brand")
        self.price = input("Enter the Price")
        self.color = input("Enter the Color")
        self.year = int(input("Enter the Year"))
    def display_vehicle(self):
        print(" Brand  :",self.brand)
        print(" Price  :",self.price)
        print(" Color  :",self.color)
        print(" Year   :",self.year)

class Car(Vehicle):
    def __init__(self):
        self.num_doors=""
        self.fuel_type=""
    def car_data(self):
        self.num_doors=int(input("Enter number of doors in car"))
        self.fuel_type=input("Enter fuel type of car")
    def display_car(self):
        print("Number of Doors  :",self.num_doors)
        print("Fuel type  :",self.fuel_type)

class Bike(Vehicle):
    def __init__(self):
        self.engine_cc=""
    def bike_data(self):
        self.engine_cc = int(input("Enter bike engine CC"))
    def display_bike(self):
        print("Bike Engine CC  :", self.engine_cc)

class Bus(Vehicle):
    def __init__(self):
        self.seat=""
        self.route=""
    def bus_data(self):
        self.seat = int(input("Enter bus seating capacity"))
        self.route=input("Enter Bus Route")
    def display_bus(self):
        print("Bus Seating Capacity  :", self.seat)
        print("Bus Route  :",self.route)

vehicle_type=input("Enter the Vehicle type(Car/Bike/Bus)").strip().lower()

if vehicle_type=="car":
    obj=Car()
    print("Enter Car Details......")
    obj.vehicle_data()
    obj.car_data()
    print("*****CAR DATA*****")
    obj.display_vehicle()
    obj.display_car()
elif vehicle_type=="bike":
    obj=Bike()
    print("Enter Bike Details......")
    obj.vehicle_data()
    obj.bike_data()
    print("*****BIKE DATA*****")
    obj.display_vehicle()
    obj.display_bike()
elif vehicle_type=="bus":
    obj=Bus()
    print("Enter Bus Details......")
    obj.vehicle_data()
    obj.bus_data()
    print("*****BUS DATA*****")
    obj.display_vehicle()
    obj.display_bus()
else:
    print("Invalid Vehicle Name")