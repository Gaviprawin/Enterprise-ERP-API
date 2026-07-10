from sqlalchemy.orm import Session

from app.models.inventory_reconciliation_model import InventoryReconciliation
from app.models.product_model import Product


class InventoryReconciliationRepository:

    def create(
        self,
        db: Session,
        reconciliation: InventoryReconciliation
    ):
        db.add(reconciliation)
        db.commit()
        db.refresh(reconciliation)
        return reconciliation

    def get_all(
        self,
        db: Session
    ):
        return db.query(
            InventoryReconciliation
        ).all()

    def get_by_id(
        self,
        db: Session,
        reconciliation_id: int
    ):
        return (
            db.query(InventoryReconciliation)
            .filter(
                InventoryReconciliation.id == reconciliation_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        reconciliation: InventoryReconciliation
    ):
        db.commit()
        db.refresh(reconciliation)
        return reconciliation

    def delete(
        self,
        db: Session,
        reconciliation: InventoryReconciliation
    ):
        db.delete(reconciliation)
        db.commit()

    def get_product(
        self,
        db: Session,
        product_id: int
    ):
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )


repository = InventoryReconciliationRepository()