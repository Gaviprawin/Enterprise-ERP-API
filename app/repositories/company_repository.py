from sqlalchemy.orm import Session

from app.models.company_model import Company


class CompanyRepository:

    def create(self, db: Session, company: Company):
        db.add(company)
        db.commit()
        db.refresh(company)
        return company

    def get_all(self, db: Session):
        return db.query(Company).all()

    def get_by_id(self, db: Session, company_id: int):
        return db.query(Company).filter(
            Company.id == company_id
        ).first()

    def get_by_name(self, db: Session, name: str):
        return db.query(Company).filter(
            Company.name == name
        ).first()

    def get_by_email(self, db: Session, email: str):
        return db.query(Company).filter(
            Company.email == email
        ).first()

    def update(self, db: Session, company: Company):
        db.commit()
        db.refresh(company)
        return company

    def delete(self, db: Session, company: Company):
        company.is_active = False
        db.commit()
        db.refresh(company)
        return company