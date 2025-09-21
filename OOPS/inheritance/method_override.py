class Animal:
    def function1(self):
        print("Inside class Animal....")
    def myfunction(self):
        print("Animal makes sound...")
class Dog(Animal):
    def function2(self):
        print("Inside class Dog....")
    def myfunction(self):
        print("The dog barks...")

obj1=Animal()
obj1.function1()
obj1.myfunction()

obj2=Dog()
obj2.function2()
obj2.myfunction()