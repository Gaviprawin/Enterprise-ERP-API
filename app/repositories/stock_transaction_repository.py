from sqlalchemy.orm import Session

from app.models.stock_transaction_model import StockTransaction
from app.schemas.stock_transaction_schema import (
    StockTransactionCreate,
    StockTransactionUpdate,
)


class StockTransactionRepository:

    def create(
        self,
        db: Session,
        transaction: StockTransactionCreate
    ):
        db_transaction = StockTransaction(
            **transaction.model_dump()
        )

        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)

        return db_transaction

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(StockTransaction)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        transaction_id: int
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.id == transaction_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        transaction_id: int,
        transaction: StockTransactionUpdate
    ):
        db_transaction = self.get_by_id(
            db,
            transaction_id
        )

        if not db_transaction:
            return None

        update_data = transaction.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_transaction,
                key,
                value
            )

        db.commit()
        db.refresh(db_transaction)

        return db_transaction

    def delete(
        self,
        db: Session,
        transaction_id: int
    ):
        db_transaction = self.get_by_id(
            db,
            transaction_id
        )

        if not db_transaction:
            return None

        db.delete(db_transaction)
        db.commit()

        return db_transaction

    def get_by_inventory(
        self,
        db: Session,
        inventory_id: int
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.inventory_id == inventory_id
            )
            .all()
        )

    def get_by_reference(
        self,
        db: Session,
        reference_type: str,
        reference_id: int
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.reference_type == reference_type,
                StockTransaction.reference_id == reference_id
            )
            .all()
        )

    def get_by_transaction_type(
        self,
        db: Session,
        transaction_type: str
    ):
        return (
            db.query(StockTransaction)
            .filter(
                StockTransaction.transaction_type == transaction_type
            )
            .all()
        )