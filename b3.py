from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post('/registrations', status_code = 201)
def post_registration(registration: RegistrationCreate):
    student_exist = False

    for student in students:
        if student['id'] == registration.student_id:
            student_exist = True
            break

    if student_exist == False:
        return {
            'detail': "Sinh viên không tồn tại"
        }
    
    course_exist = False

    for course in courses:
        if course['id'] == registration.course_id:
            course_exist = True
            break

    if course_exist == False:
        return {
            "detail": "Khóa học không tồn tại"
        }
    
    for r in registrations:
        if r['student_id'] == registration.student_id and r['course_id'] == registration.course_id:
            return {
                "detail": "Student already registered this course"
            }
        
    total = 0

    for r in registrations:
        if r["course_id"] == registration.course_id:
            total += 1

    for course in courses:
        if course['id'] == registration.course_id:
            if total >= courses['capacity']:
                return {
                    "detail": "Course is full"
                }
            break

    new_registration = {
        "id": len(registrations) + 1, 
        "student_id": registration.student_id, 
        "course_id": registration.course_id
    }

    registrations.append(new_registration)

    return {
        "message": "Đăng kí khóa học thành công",
        "data": new_registration
    }