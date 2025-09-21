class Myclass:
    def __init__(self,name,age,place):
        self.__Name=name
        self.__Age=age
        self.__Place=place
    def __display_data(self):
        print("Name  :",self.__Name)
        print("Age   :",self.__Age)
        print("Place :",self.__Place)
    def access_private_fn(self):
        self.__display_data()

obj=Myclass("Diya",20,"TVM")
obj.access_private_fn()