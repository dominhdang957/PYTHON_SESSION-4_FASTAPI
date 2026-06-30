from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

students = []

class StudentSchema(BaseModel):
    full_name : str = Field(...,min_length=3)
    email     : str = Field(..., pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    age       : int = Field(..., ge=15 , le=60)
    course    : str
    phone     : str = Field(min_length=10 , max_length=11)
    note      : str = Field (max_length=200)

@app.post("/students/register")
def create_student(student : StudentSchema):
    new_register = {
        "full_name": student.full_name.title(),
        "email"    : student.email.lower(),
        "age"      : student.age,
        "course"   : student.course.capitalize(),
        "phone"    : student.phone,
        "note"     : student.note
    }

    students.append(new_register)
    return {
        "status_code":200,
        "message":"Bạn đã đăng ký sinh viên thành công",
        "register":new_register
    }


# tôi đã validate dữ liệu đầu vào ở class StudentSchema rồi nêu lỗi gì nó sẽ hiện ra hết nên tôi không cần phải validate nữa 
# bạn có thể kiểm tra xem đã hợp lý chưa
