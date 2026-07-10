from sqlalchemy.orm import Session

from app.models.vendor_payment_model import VendorPayment


class VendorPaymentRepository:

    def create(
        self,
        db: Session,
        vendor_payment: VendorPayment
    ):
        db.add(vendor_payment)
        db.commit()
        db.refresh(vendor_payment)
        return vendor_payment

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(VendorPayment)
            .order_by(VendorPayment.id.desc())
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        payment_id: int
    ):
        return (
            db.query(VendorPayment)
            .filter(
                VendorPayment.id == payment_id
            )
            .first()
        )

    def get_by_payment_number(
        self,
        db: Session,
        payment_number: str
    ):
        return (
            db.query(VendorPayment)
            .filter(
                VendorPayment.payment_number == payment_number
            )
            .first()
        )

    def update(
        self,
        db: Session,
        vendor_payment: VendorPayment
    ):
        db.commit()
        db.refresh(vendor_payment)
        return vendor_payment

    def delete(
        self,
        db: Session,
        vendor_payment: VendorPayment
    ):
        db.delete(vendor_payment)
        db.commit()