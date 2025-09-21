class A:
    def functionA(self):
        print("Inside Parent Class A")

class B(A):
    def functionB(self):
        print("Inside Child Class B")

class C(A):
    def functionC(self):
        print("Inside Child Class C")

class D(A):
    def functionD(self):
        print("Inside Child Class D")

obj1=B()
obj1.functionA()
obj1.functionB()

obj2=C()
obj2.functionA()
obj2.functionC()

obj3=D()
obj3.functionA()
obj3.functionD()