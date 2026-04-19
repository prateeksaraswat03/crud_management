from sqlalchemy import Column, String, Integer, ForeignKey, Float, Date
from sqlalchemy.orm import relationship
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    salary = Column(Float, nullable=False)
    email = Column(String(100), unique=True, index=True)
    dob = Column(Date)

    students = relationship("Student", back_populates="employee")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    emp_id = Column(Integer, ForeignKey("employees.id"))
    course = Column(String(100), nullable=False)
    age = Column(Integer)

    employee = relationship("Employee", back_populates="students")