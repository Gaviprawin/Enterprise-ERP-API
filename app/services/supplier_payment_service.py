from sqlalchemy.orm import Session

from app.repositories.supplier_payment_repository import (
    SupplierPaymentRepository,
)
from app.schemas.supplier_payment_schema import (
    SupplierPaymentCreate,
    SupplierPaymentUpdate,
)


class SupplierPaymentService:

    def __init__(self):
        self.repository = SupplierPaymentRepository()

    def create(
        self,
        db: Session,
        supplier_payment: SupplierPaymentCreate
    ):
        return self.repository.create(
            db,
            supplier_payment
        )

    def get_all(
        self,
        db: Session
    ):
        return self.repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        supplier_payment_id: int
    ):
        return self.repository.get_by_id(
            db,
            supplier_payment_id
        )

    def update(
        self,
        db: Session,
        supplier_payment_id: int,
        supplier_payment: SupplierPaymentUpdate
    ):
        return self.repository.update(
            db,
            supplier_payment_id,
            supplier_payment
        )

    def delete(
        self,
        db: Session,
        supplier_payment_id: int
    ):
        return self.repository.delete(
            db,
            supplier_payment_id
        )