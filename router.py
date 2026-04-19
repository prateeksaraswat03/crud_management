from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud,schemas

router = APIRouter(tags=["Management System"])
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/employees/")
def create_emp(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, emp)

@router.get("/employees/")
def get_all_emp(db: Session = Depends(get_db)):
    return crud.get_employees(db)

@router.get("/employees/{emp_id}")
def read_one(emp_id: int, db: Session = Depends(get_db)):
    return crud.get_employee_by_id(db, emp_id)

@router.put("/employees/{emp_id}")
def update_emp(emp_id: int, emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.update_employee(db, emp_id, emp)

@router.delete("/employees/{emp_id}")
def delete_emp(emp_id: int, db: Session = Depends(get_db)):
    return crud.delete_employee(db, emp_id)


@router.post("/students/")
def create_stu(stu: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, stu)

@router.get("/students/")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@router.put("/students/{stu_id}")
def update_stu(stu_id: int, stu: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.update_student(db, stu_id, stu)

@router.delete("/students/{stu_id}")
def delete_stu(stu_id: int, db: Session = Depends(get_db)):
    return crud.delete_student(db, stu_id)