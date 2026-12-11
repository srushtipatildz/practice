from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector  # pyright:ignore[reportMissingImports]

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Srushti@123",
    database="IMCC"
)

print("Database connected successfully")

app = FastAPI()

class StudentCreate(BaseModel):
    id:str
    name: str
    email: EmailStr
    course: str

@app.get("/")
def greet():
    return {
        "result": "Welcome to Task 2"
    }

@app.post("/students")
def create_student(student: StudentCreate):

    cursor = connection.cursor()

    query = """
    INSERT INTO students (id,name, email, course)
    VALUES (%s, %s, %s,%s)
    """

    values = (student.id,student.name, student.email, student.course)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {
        "message": "Student inserted successfully"
    }