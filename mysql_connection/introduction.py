import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ragini@8595"
)
print(mydb)

mycursor=mydb.cursor()
mycursor.execute("show databases")
for i in mycursor:
    print(i)