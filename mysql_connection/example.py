import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ragini@8595",
    database="february_2025"
)

obj=mydb.cursor()
obj.execute("show tables")
for i in obj:
    print(i)