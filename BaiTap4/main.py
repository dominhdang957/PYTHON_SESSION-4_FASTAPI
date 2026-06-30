from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field


app = FastAPI()
students = []

class StudentSchema(BaseModel):
    full_name : str = Field(...,  min_length=3)
    email     : str = Field(..., pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    age       : int = Field(..., gt=1  , lt= 100)
    course    : str
    phone     : str


@app.post("/students")
def create_student(student : StudentSchema):
    for stu in students:
        if stu['email'].lower() == student.email.lower():
            raise HTTPException(status_code=400,detail="Email đã tồn tại trong danh sách!")
    new_student = {
        "full_namme":student.full_name,
        "email"     : student.email,
        "age"       : student.age,
        "course"    : student.course,
        "phone"     : student.phone
    }

    students.append(new_student)

    message = "Bạn đã thê học viên thành công" if students else "Bạn thêm học viên thất bại"

    return {
        "message":message,
        "data"   : students
    }





