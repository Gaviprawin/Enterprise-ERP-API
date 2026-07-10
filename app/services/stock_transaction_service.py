from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.stock_transaction_model import StockTransaction
from app.schemas.stock_transaction_schema import (
    StockTransactionCreate,
    StockTransactionUpdate
)
from app.repositories.stock_transaction_repository import (
    StockTransactionRepository
)


class StockTransactionService:

    def __init__(self):
        self.repository = StockTransactionRepository()

    def create(
        self,
        db: Session,
        transaction: StockTransactionCreate
    ) -> StockTransaction:

        return self.repository.create(
            db=db,
            transaction=transaction
        )

    def get_all(
        self,
        db: Session
    ):

        return self.repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        transaction_id: int
    ):

        transaction = self.repository.get_by_id(
            db,
            transaction_id
        )

        if not transaction:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stock Transaction not found"
            )

        return transaction

    def update(
        self,
        db: Session,
        transaction_id: int,
        transaction: StockTransactionUpdate
    ):

        existing = self.repository.get_by_id(
            db,
            transaction_id
        )

        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stock Transaction not found"
            )

        return self.repository.update(
            db=db,
            db_transaction=existing,
            transaction=transaction
        )

    def delete(
        self,
        db: Session,
        transaction_id: int
    ):

        existing = self.repository.get_by_id(
            db,
            transaction_id
        )

        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Stock Transaction not found"
            )

        self.repository.delete(
            db=db,
            db_transaction=existing
        )

        return {
            "message": "Stock Transaction deleted successfully"
        }