from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date


class StudentCreate(BaseModel):
    name: str
    emp_id: int
    course: str
    age: int


class StudentUpdate(BaseModel):  
    name: Optional[str] = None
    emp_id: Optional[int] = None
    course: Optional[str] = None
    age: Optional[int] = None


class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)




class EmployeeCreate(BaseModel):
    name: str
    salary: float
    email: str
    dob: date  


class EmployeeResponse(EmployeeCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)