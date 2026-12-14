from fastapi import FastAPI
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel, EmailStr
 
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Srushti@123",
    database="IMCC"
)
print("Database connected successfully!!!!")

app = FastAPI()

class TeacherCreate(BaseModel):
    id:str
    name: str
    subject: str

@app.get("/")
def greet():
    return {
            "result": "Welcome to Task Day 02"
        }
@app.post("/teachers")
def create_student(teacher: TeacherCreate):

    cursor = connection.cursor()

    query = """
    INSERT INTO teacher (id ,name , subject)
    VALUES (%s, %s,%s)
    """

    values = (teacher.id,teacher.name, teacher.subject)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {
        "message": "Teacher inserted successfully"
    }

@app.get("/teachers")
def get_teachers():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM teacher")

    teachers = cursor.fetchall()

    cursor.close()

    return teachers