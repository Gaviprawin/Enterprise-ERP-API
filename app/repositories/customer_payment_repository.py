from sqlalchemy.orm import Session

from app.models.customer_payment_model import CustomerPayment
from app.schemas.customer_payment_schema import (
    CustomerPaymentCreate,
    CustomerPaymentUpdate,
)


class CustomerPaymentRepository:

    def create(
        self,
        db: Session,
        payment: CustomerPaymentCreate
    ):
        db_payment = CustomerPayment(**payment.model_dump())

        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)

        return db_payment

    def get_by_id(
        self,
        db: Session,
        payment_id: int
    ):
        return (
            db.query(CustomerPayment)
            .filter(CustomerPayment.id == payment_id)
            .first()
        )

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(CustomerPayment)
            .all()
        )

    def update(
        self,
        db: Session,
        payment_id: int,
        payment: CustomerPaymentUpdate
    ):
        db_payment = self.get_by_id(db, payment_id)

        if not db_payment:
            return None

        update_data = payment.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_payment, key, value)

        db.commit()
        db.refresh(db_payment)

        return db_payment

    def delete(
        self,
        db: Session,
        payment_id: int
    ):
        db_payment = self.get_by_id(db, payment_id)

        if not db_payment:
            return None

        db.delete(db_payment)
        db.commit()

        return db_payment