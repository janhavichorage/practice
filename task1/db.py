import mysql.connector
connection=mysql.connector.connnect(
    host="localhost",
    use="root",
    password="root",
    database="collegedatabase"
)
print("database connected successfully")
cursor=connection.cursor()

query="""

Insert INTO students(s_id,sName,roll_no)values(%s,%s,%s)"""
values=(1,"Rahul",40)
cursor.execute(query,values)

connection.commit()
print("student inserted successfully")