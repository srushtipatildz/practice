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

#Health Check
@app.get("/")
def greet():
    return {
            "result": "Welcome to Task Day 03"
    }
# Post:
@app.post("/teachers")
def create_teacher(teacher: TeacherCreate):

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
# Update:
@app.put("/teacher/{id}")
def update_teachers(id: str, teacher: TeacherCreate):
    cursor = connection.cursor()
    query = """
    UPDATE teacher
    SET name = %s, subject = %s 
    WHERE id = %s
    """
    values = (teacher.name, teacher.subject, teacher.id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher updated successfully"
    }

# Delete:
@app.delete("/teachers/{id}")
def delete_teachers(id: str):
    cursor = connection.cursor()
    query = """
    DELETE FROM teacher 
    WHERE id = %s
    """
    cursor.execute(query, (id,))
    connection.commit()
    cursor.close()
    return {
        "message": "Teacher deleted successfully"
    }

# Get Info:
@app.get("/teachers")
def get_teachers():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM teacher")

    teachers = cursor.fetchall()

    cursor.close()

    return teachers