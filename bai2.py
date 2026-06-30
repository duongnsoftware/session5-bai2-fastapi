from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Danh sách đăng ký mock ban đầu
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

# Sửa đổi: Thêm status_code=201 định nghĩa phản hồi tạo mới thành công
@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    
    if any(e["student_id"] == enrollment.student_id and e["course_id"] == enrollment.course_id for e in enrollments):
        raise HTTPException(status_code=400, detail="Học viên đã đăng ký khóa học này.")

    # 2. Nếu không trùng, tiến hành tạo mới dữ liệu đăng ký khóa học
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    
    # 3. Thêm bản ghi mới vào database tạm thời (list)
    enrollments.append(new_enrollment)
    
    # 4. Trả về kết quả và data vừa tạo
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }