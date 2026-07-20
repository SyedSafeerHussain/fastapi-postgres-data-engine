import psycopg2 
from fastapi import FastAPI
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

connection=psycopg2.connect(
    host='localhost',
    database='student_portal',
    user='postgres',
    password='admin123'
)
table_query="""
CREATE TABLE IF NOT EXISTS students(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    roll_no INT NOT NULL,
    age INT NOT NULL,
    grade DECIMAL(10,2) NOT NULL,
    department VARCHAR(50) NOT NULL
)
"""
cursor=connection.cursor()
cursor.execute(table_query)
connection.commit()  
cursor.close()

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Student(BaseModel):
    name:str
    roll_no: int
    age:int
    grade:float
    department:str

@app.post("/add")
def insert_student(student_data: Student):
    cursor=connection.cursor()
    Inser_query="INSERT INTO students(name,roll_no,age,grade,department) VALUES (%s,%s ,%s,%s,%s);"
    cursor.execute(Inser_query,(student_data.name,student_data.roll_no,student_data.age,student_data.grade,student_data.department))
    connection.commit()
    cursor.close()
    return {"message":f"Student {student_data.name} added to the database"}
@app.get("/student")
def get_all_students():
    cursor=connection.cursor(cursor_factory=RealDictCursor)
    get_query="SELECT *FROM students;"
    cursor.execute(get_query)
    rows=cursor.fetchall()
    cursor.close()
    return {"data":rows}
@app.get("/search/{student_name}")
def search_student(student_name:str):
    cursor=connection.cursor(cursor_factory=RealDictCursor)
    search_query="SELECT * FROM students WHERE name ILIKE %s ;"
    cursor.execute(search_query,(f"%{student_name}%",))
    rows=cursor.fetchone()
    cursor.close()
    if rows:
        return {"result":rows}
    else:
        return {"result": "result not found"}
@app.get("/analytics/grades")
def calculation():
    cursor=connection.cursor(cursor_factory=RealDictCursor)
    get_query="SELECT *FROM students"
    cursor.execute(get_query)
    rows=cursor.fetchall()
    cursor.close()
    if not rows:
        return {"result": "No data available to calculate."}
    df=pd.DataFrame(rows)
    df['grade']=df['grade'].astype(float)
    overall_avg=df['grade'].mean()
    department_avg=df.groupby('department')['grade'].mean().round(2).to_dict()
    return {
        "overall_class_average": round(overall_avg, 2),
        "department_averages": department_avg
    }