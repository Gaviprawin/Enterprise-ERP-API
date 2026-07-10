from sqlalchemy.orm import Session

from app.models.barcode_model import Barcode


class BarcodeRepository:

    def create(
        self,
        db: Session,
        barcode: Barcode
    ):
        db.add(barcode)
        db.commit()
        db.refresh(barcode)
        return barcode

    def get_all(
        self,
        db: Session
    ):
        return db.query(Barcode).all()

    def get_by_id(
        self,
        db: Session,
        barcode_id: int
    ):
        return (
            db.query(Barcode)
            .filter(Barcode.id == barcode_id)
            .first()
        )

    def get_by_barcode(
        self,
        db: Session,
        barcode: str
    ):
        return (
            db.query(Barcode)
            .filter(Barcode.barcode == barcode)
            .first()
        )

    def update(
        self,
        db: Session,
        barcode: Barcode
    ):
        db.commit()
        db.refresh(barcode)
        return barcode

    def delete(
        self,
        db: Session,
        barcode: Barcode
    ):
        db.delete(barcode)
        db.commit()


repository = BarcodeRepository()