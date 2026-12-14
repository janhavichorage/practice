from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from database import get_connection

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.get("/health")
def health():
    return {"message": "I am fine"}

@app.post("/students")
def create_student(student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student.name, str(student.email), student.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student registered successfully",
        "student_id": cursor.lastrowid
    }
