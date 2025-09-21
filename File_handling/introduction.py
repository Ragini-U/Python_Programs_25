#x=open("demo.txt","x")
#x.close()

y=open("demo.txt","w")
y.write("Hello")
y.close()

f=open("demo.txt","w")
f.write("Python is simple")
f.close()

f=open("demo.txt","a")
f.write("Python is interpreted")
f.close()