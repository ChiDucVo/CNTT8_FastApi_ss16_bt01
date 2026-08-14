from fastapi import FastAPI, HTTPException, status
from datetime import datetime

from .schemas import (
    EnrollmentCreateSchema,
    EnrollmentResponseSchema,
    CourseSchema,
    StudentCoursesResponseSchema,
)

# Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="Course Management System API",
    description="API mẫu cho hệ thống quản lý sinh viên, khóa học và đăng ký."
)

# --- API Endpoints ---

@app.post(
    "/enrollments",
    response_model=EnrollmentResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Đăng ký sinh viên vào một khóa học"
)
async def enroll_course(enrollment: EnrollmentCreateSchema):
    """
    Endpoint này dùng để đăng ký một sinh viên vào một khóa học.
    Do yêu cầu, không có logic tương tác với cơ sở dữ liệu thực tế.
    Chỉ trả về dữ liệu mẫu (placeholder) theo đúng định dạng Schema.
    """
    # Trả về dữ liệu mẫu khớp với EnrollmentResponseSchema
    return EnrollmentResponseSchema(
        id=5, # ID mẫu
        student_id=enrollment.student_id,
        course_id=enrollment.course_id,
        enrolled_at=datetime.fromisoformat("2026-07-13T10:30:00") # Thời gian đăng ký mẫu
    )

@app.get(
    "/students/{student_id}/courses",
    response_model=StudentCoursesResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="Lấy danh sách các khóa học mà một sinh viên đã đăng ký"
)
async def get_student_courses(student_id: int):
    """
    Endpoint này trả về danh sách các khóa học mà một sinh viên cụ thể đã đăng ký.
    Do yêu cầu, không có logic tương tác với cơ sở dữ liệu thực tế.
    Chỉ trả về dữ liệu mẫu (placeholder) theo đúng định dạng Schema.
    """
    if student_id == 1:
        # Trả về dữ liệu mẫu cho student_id = 1
        return StudentCoursesResponseSchema(
            student_id=1,
            full_name="Nguyễn Văn An",
            courses=[
                CourseSchema(id=2, name="FastAPI Basic"),
                CourseSchema(id=1, name="Python Advanced")
            ]
        )
    # Xử lý trường hợp không tìm thấy sinh viên hoặc không có dữ liệu mẫu
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found or no courses enrolled (placeholder data).")
