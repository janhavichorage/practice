
from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)

class StudentUpdate(BaseModel):
    name: str
    course: str


@app.put("/student/{id}")
def update_student(id: int, student: StudentUpdate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name=%s,
        course=%s
    WHERE id=%s
    """

    values = (
        student.name,
        student.course,
        id
    )

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        return {"message": "Student not found"}

    cursor.close()

    return {"message": "Student updated successfully"}
