from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.stock_transaction_schema import (
    StockTransactionCreate,
    StockTransactionUpdate,
    StockTransactionResponse
)

from app.services.stock_transaction_service import (
    StockTransactionService
)

router = APIRouter(
    prefix="/stock-transactions",
    tags=["Stock Transactions"]
)

service = StockTransactionService()


@router.post(
    "",
    response_model=StockTransactionResponse
)
def create_stock_transaction(
    transaction: StockTransactionCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db=db,
        transaction=transaction
    )


@router.get(
    "",
    response_model=List[StockTransactionResponse]
)
def get_all_stock_transactions(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{transaction_id}",
    response_model=StockTransactionResponse
)
def get_stock_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db=db,
        transaction_id=transaction_id
    )


@router.put(
    "/{transaction_id}",
    response_model=StockTransactionResponse
)
def update_stock_transaction(
    transaction_id: int,
    transaction: StockTransactionUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db=db,
        transaction_id=transaction_id,
        transaction=transaction
    )


@router.delete(
    "/{transaction_id}"
)
def delete_stock_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db=db,
        transaction_id=transaction_id
    )