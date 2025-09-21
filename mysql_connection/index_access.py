import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ragini@8595",
    database="february_2025"
)

obj=mydb.cursor()
obj.execute("select * from customer")
result=obj.fetchall()
for i in result:
    print("Customer Name:",i[1])