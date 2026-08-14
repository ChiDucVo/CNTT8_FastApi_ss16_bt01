from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship

from database import Base


# Bảng trung gian Employee - Project
employee_project = Table(
    "employee_project",
    Base.metadata,
    Column(
        "employee_id",
        Integer,
        ForeignKey("employees.id"),
        primary_key=True
    ),
    Column(
        "project_id",
        Integer,
        ForeignKey("projects.id"),
        primary_key=True
    )
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Quan hệ 1 - N với Employee
    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Khóa ngoại tới Department
    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    # Quan hệ N - 1 với Department
    department = relationship(
        "Department",
        back_populates="employees"
    )

    # Quan hệ 1 - 1 với Device
    device = relationship(
        "Device",
        back_populates="employee",
        uselist=False
    )

    # Quan hệ N - N với Project
    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    # Khóa ngoại tới Employee
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True
    )

    # Quan hệ 1 - 1 với Employee
    employee = relationship(
        "Employee",
        back_populates="device"
    )


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(
        String(100),
        nullable=False
    )

    # Quan hệ N - N với Employee
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )


# Quan hệ	                                  Code sai	                                         Code đúng
# Department – Employee (1-N)	          back_populates="department_id"	                back_populates="department"
# Employee – Device (1-1)	            Không có unique, không có uselist=False	           unique=True + uselist=False
# Employee – Project (N-N)	                      Thiếu secondary	                          secondary=employee_project