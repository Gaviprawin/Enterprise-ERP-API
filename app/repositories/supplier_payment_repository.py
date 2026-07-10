from sqlalchemy.orm import Session

from app.models.supplier_payment_model import SupplierPayment
from app.schemas.supplier_payment_schema import (
    SupplierPaymentCreate,
    SupplierPaymentUpdate,
)


class SupplierPaymentRepository:

    def create(
        self,
        db: Session,
        supplier_payment: SupplierPaymentCreate
    ):
        db_supplier_payment = SupplierPayment(
            **supplier_payment.model_dump()
        )

        db.add(db_supplier_payment)
        db.commit()
        db.refresh(db_supplier_payment)

        return db_supplier_payment

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(SupplierPayment)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        supplier_payment_id: int
    ):
        return (
            db.query(SupplierPayment)
            .filter(
                SupplierPayment.id == supplier_payment_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        supplier_payment_id: int,
        supplier_payment: SupplierPaymentUpdate
    ):
        db_supplier_payment = self.get_by_id(
            db,
            supplier_payment_id
        )

        if not db_supplier_payment:
            return None

        update_data = supplier_payment.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_supplier_payment,
                key,
                value
            )

        db.commit()
        db.refresh(db_supplier_payment)

        return db_supplier_payment

    def delete(
        self,
        db: Session,
        supplier_payment_id: int
    ):
        db_supplier_payment = self.get_by_id(
            db,
            supplier_payment_id
        )

        if not db_supplier_payment:
            return None

        db.delete(db_supplier_payment)
        db.commit()

        return db_supplier_payment