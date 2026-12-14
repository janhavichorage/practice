
from fastapi import FastAPI
import mysql.connector

app = FastAPI()

# Database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)

@app.get("/health")
def health():
    return {"message": "I am fine"}

@app.get("/students")
def get_student():
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students
