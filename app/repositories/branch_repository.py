from sqlalchemy.orm import Session

from app.models.branch_model import Branch


class BranchRepository:

    def create(self, db: Session, branch: Branch):
        db.add(branch)
        db.commit()
        db.refresh(branch)
        return branch

    def get_all(self, db: Session):
        return db.query(Branch).all()

    def get_by_id(self, db: Session, branch_id: int):
        return db.query(Branch).filter(
            Branch.id == branch_id
        ).first()

    def get_by_name(self, db: Session, company_id: int, name: str):
        return db.query(Branch).filter(
            Branch.company_id == company_id,
            Branch.name == name
        ).first()

    def update(self, db: Session, branch: Branch):
        db.commit()
        db.refresh(branch)
        return branch

    def delete(self, db: Session, branch: Branch):
        db.delete(branch)
        db.commit()


repository = BranchRepository()