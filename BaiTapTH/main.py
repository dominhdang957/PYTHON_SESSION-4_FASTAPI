from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_student():
    return {
        "status_code":200,
        "message":"Lấy toàn bộ danh sách khóa học",
        "data":courses
    }

@app.get("/courses/search")
def search_courses(mode : str = None , category : str = None):
    filter_course = courses.copy()

    if mode :
        filter_course = [course for course in filter_course if mode.strip().lower() in course['mode'].lower()]
    
    if category:
        filter_course = [course for course in filter_course if category.strip().lower() in course['category'].lower()]
    
    return {
        "status_code" : 200,
        "message"  : "Lấy danh sách khóa học thành công",
        "data"    : filter_course
    }


@app.get("/courses/{course_id}")
def get_student(course_id : int):
    for course in courses:
        if course['id'] == course_id:
            return {
        "status_code":200,
        "message":"Lấy danh sách khóa học",
        "data":course
    }
    
    return {
        "message":"không tìm thấy"
    }