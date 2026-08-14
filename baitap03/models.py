from datetime import datetime
from sqlalchemy import ForeignKey, String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

# Import Base từ database.py
from .database import Base

# Model cho bảng Student
class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="ACTIVE", server_default="ACTIVE") # Mặc định là 'ACTIVE'

    # Thiết lập mối quan hệ One-to-Many với Enrollment
    # back_populates="student" liên kết với thuộc tính 'student' trong model Enrollment
    enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="student")

    # Thiết lập mối quan hệ Many-to-Many với Course thông qua bảng Enrollment
    # secondary="enrollments" chỉ định bảng trung gian
    # back_populates="students" liên kết với thuộc tính 'students' trong model Course
    courses: Mapped[list["Course"]] = relationship(secondary="enrollments", back_populates="students")

    def __repr__(self):
        return f"<Student(id={self.id}, full_name='{self.full_name}')>"

# Model cho bảng Course
class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    max_students: Mapped[int] = mapped_column(Integer, nullable=False)

    # Thiết lập mối quan hệ One-to-Many với Enrollment
    # back_populates="course" liên kết với thuộc tính 'course' trong model Enrollment
    enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="course")

    # Thiết lập mối quan hệ Many-to-Many với Student thông qua bảng Enrollment
    # secondary="enrollments" chỉ định bảng trung gian
    # back_populates="courses" liên kết với thuộc tính 'courses' trong model Student
    students: Mapped[list["Student"]] = relationship(secondary="enrollments", back_populates="courses")

    def __repr__(self):
        return f"<Course(id={self.id}, name='{self.name}')>"

# Model cho bảng Enrollment (bảng trung gian N-N)
class Enrollment(Base):
    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    
    # Khóa ngoại trỏ đến students.id
    student_id: Mapped[int] = mapped_column(Integer, ForeignKey("students.id"), nullable=False)
    
    # Khóa ngoại trỏ đến courses.id
    course_id: Mapped[int] = mapped_column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Thời gian đăng ký, tự động lấy thời gian hiện tại của server DB
    enrolled_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)

    # Thiết lập mối quan hệ Many-to-One với Student
    # back_populates="enrollments" liên kết với thuộc tính 'enrollments' trong model Student
    student: Mapped["Student"] = relationship(back_populates="enrollments")
    
    # Thiết lập mối quan hệ Many-to-One với Course
    # back_populates="enrollments" liên kết với thuộc tính 'enrollments' trong model Course
    course: Mapped["Course"] = relationship(back_populates="enrollments")

    def __repr__(self):
        return f"<Enrollment(id={self.id}, student_id={self.student_id}, course_id={self.course_id})>"
