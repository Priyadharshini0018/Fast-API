from fastapi import FastAPI
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    course: str

app = FastAPI()
 

@app.get("/student")
def get_student():
    return{"student":["Priya","Dharshini","Moni","Kowshii","Somaa"]}

@app.post("/student")
def add_student(student:Student):
    return{"Message":"student added successfully",
           "student_Details":student}

@app.get("/student/{student_id}")
def get_student_by_id(student_id:int):
    return {"student id ": student_id,
            "message":"Student details retrieved successfully"}

@app.get("/search")
def search_student(name: str):

    return {
        "message": "Student found",
        "student_name": name
    }