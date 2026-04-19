from sqlalchemy.orm import Session
import model ,schemas

def create_employee(db:Session,emp:schemas.EmployeeCreate):
    new_emp=model.Employee(**emp.model_dump())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp
def get_employees(db: Session):
    return db.query(model.Employee).all()

def update_employee(db: Session, emp_id: int, emp: schemas.EmployeeCreate):
    employee = db.query(model.Employee).filter(model.Employee.id == emp_id).first()
    if not employee:
        return None

    for key, value in emp.dict().items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)
    return employee

def delete_employee(db: Session, emp_id: int):
    employee = db.query(model.Employee).filter(model.Employee.id == emp_id).first()
    if not employee:
        return None

    db.delete(employee)
    db.commit()
    return {"message": "Employee deleted"}


def create_student(db: Session, stu: schemas.StudentCreate):
    new_stu = model.Student(**stu.model_dump())
    db.add(new_stu)
    db.commit()
    db.refresh(new_stu)
    return new_stu


def get_students(db: Session):
    return db.query(model.Student).all()
def update_student(db: Session, stu_id: int, stu: schemas.StudentCreate):
    student = db.query(model.Student).filter(model.Student.id == stu_id).first()
    if not student:
        return None

    for key, value in stu.dict().items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student

def delete_student(db: Session, stu_id: int):
    student = db.query(model.Student).filter(model.Student.id == stu_id).first()
    if not student:
        return None

    db.delete(student)
    db.commit()
    return {"message": "Student deleted"}
