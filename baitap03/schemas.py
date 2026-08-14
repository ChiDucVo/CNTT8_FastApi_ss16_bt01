from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import List

# Schema cho Course, được sử dụng trong các phản hồi lồng nhau
class CourseSchema(BaseModel):
    id: int
    name: str

    # Cho phép Pydantic tạo một model từ các thuộc tính của ORM
    model_config = ConfigDict(from_attributes=True)

# Schema cho dữ liệu đầu vào khi tạo một đăng ký (Enrollment)
class EnrollmentCreateSchema(BaseModel):
    student_id: int
    course_id: int

# Schema cho dữ liệu phản hồi khi tạo hoặc lấy thông tin đăng ký (Enrollment)
class EnrollmentResponseSchema(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    # Cho phép Pydantic tạo một model từ các thuộc tính của ORM
    model_config = ConfigDict(from_attributes=True)

# Schema cho dữ liệu phản hồi khi lấy danh sách khóa học của một sinh viên
class StudentCoursesResponseSchema(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseSchema]  # Danh sách các CourseSchema được lồng vào

    # Cho phép Pydantic tạo một model từ các thuộc tính của ORM
    model_config = ConfigDict(from_attributes=True)
