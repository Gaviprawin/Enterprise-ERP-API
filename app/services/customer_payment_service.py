from sqlalchemy.orm import Session

from app.repositories.customer_payment_repository import (
    CustomerPaymentRepository,
)
from app.schemas.customer_payment_schema import (
    CustomerPaymentCreate,
    CustomerPaymentUpdate,
)


class CustomerPaymentService:

    def __init__(self):
        self.repository = CustomerPaymentRepository()

    def create(
        self,
        db: Session,
        payment: CustomerPaymentCreate
    ):
        return self.repository.create(
            db,
            payment
        )

    def get_by_id(
        self,
        db: Session,
        payment_id: int
    ):
        return self.repository.get_by_id(
            db,
            payment_id
        )

    def get_all(
        self,
        db: Session
    ):
        return self.repository.get_all(
            db
        )

    def update(
        self,
        db: Session,
        payment_id: int,
        payment: CustomerPaymentUpdate
    ):
        return self.repository.update(
            db,
            payment_id,
            payment
        )

    def delete(
        self,
        db: Session,
        payment_id: int
    ):
        return self.repository.delete(
            db,
            payment_id
        )