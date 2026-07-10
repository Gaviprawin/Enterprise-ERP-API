from sqlalchemy.orm import Session

from app.models.department_model import Department


class DepartmentRepository:

    def create(self, db: Session, department: Department):
        db.add(department)
        db.commit()
        db.refresh(department)
        return department

    def get_all(self, db: Session):
        return db.query(Department).all()

    def get_by_id(self, db: Session, department_id: int):
        return (
            db.query(Department)
            .filter(Department.id == department_id)
            .first()
        )

    def get_by_name(self, db: Session, branch_id: int, name: str):
        return (
            db.query(Department)
            .filter(
                Department.branch_id == branch_id,
                Department.name == name
            )
            .first()
        )

    def update(self, db: Session, department: Department):
        db.commit()
        db.refresh(department)
        return department

    def delete(self, db: Session, department: Department):
        db.delete(department)
        db.commit()


repository = DepartmentRepository()