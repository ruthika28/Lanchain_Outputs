from pydantic import BaseModel, Field


#pydantic = A data validation and settings management library for Python, based on type annotations. It allows you to define data models with type hints and provides automatic validation and parsing of input data.

class Student(BaseModel):
    name: str = Field(..., description="The name of the student")
    age: int = Field(..., description="The age of the student")
    grade: str = Field(..., description="The grade of the student")

new_student = {'name': 'John Doe', 'age': '20', 'grade': 'A'}
student = Student(**new_student)
print(student)
