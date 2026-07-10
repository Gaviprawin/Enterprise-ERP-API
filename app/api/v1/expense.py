from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.expense_schema import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse,
)

from app.services.expense_service import (
    ExpenseService,
)

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

service = ExpenseService()


@router.post(
    "",
    response_model=ExpenseResponse
)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        expense
    )


@router.get(
    "",
    response_model=List[ExpenseResponse]
)
def get_all_expenses(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = service.get_by_id(
        db,
        expense_id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseUpdate,
    db: Session = Depends(get_db)
):
    updated_expense = service.update(
        db,
        expense_id,
        expense
    )

    if not updated_expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return updated_expense


@router.delete(
    "/{expense_id}"
)
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    deleted = service.delete(
        db,
        expense_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully"
    }