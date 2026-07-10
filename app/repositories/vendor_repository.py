from sqlalchemy.orm import Session

from app.models.vendor_model import Vendor


class VendorRepository:

    def create(self, db: Session, vendor: Vendor):
        db.add(vendor)
        db.commit()
        db.refresh(vendor)
        return vendor

    def get_all(self, db: Session):
        return db.query(Vendor).all()

    def get_by_id(self, db: Session, vendor_id: int):
        return db.query(Vendor).filter(
            Vendor.id == vendor_id
        ).first()

    def get_by_email(self, db: Session, email: str):
        return db.query(Vendor).filter(
            Vendor.email == email
        ).first()

    def update(self, db: Session):
        db.commit()

    def delete(self, db: Session, vendor: Vendor):
        db.delete(vendor)
        db.commit()


repository = VendorRepository()