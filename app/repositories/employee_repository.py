from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.employee_model import Employee


class EmployeeRepository:

    def create(self, db: Session, employee: Employee):
        db.add(employee)
        db.commit()
        db.refresh(employee)
        return employee

    def get_all(self, db: Session):
        return db.query(Employee).all()

    def get_by_id(self, db: Session, employee_id: int):
        return (
            db.query(Employee)
            .filter(Employee.id == employee_id)
            .first()
        )

    def get_by_email(self, db: Session, email: str):
        return (
            db.query(Employee)
            .filter(Employee.email == email)
            .first()
        )

    def get_by_phone(self, db: Session, phone: str):
        return (
            db.query(Employee)
            .filter(Employee.phone == phone)
            .first()
        )

    def get_last_employee(self, db: Session):
        return (
            db.query(Employee)
            .order_by(desc(Employee.id))
            .first()
        )

    def update(self, db: Session, employee: Employee):
        db.commit()
        db.refresh(employee)
        return employee

    def delete(self, db: Session, employee: Employee):
        db.delete(employee)
        db.commit()


repository = EmployeeRepository()