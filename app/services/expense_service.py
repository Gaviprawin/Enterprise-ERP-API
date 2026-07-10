from sqlalchemy.orm import Session

from app.repositories.expense_repository import (
    ExpenseRepository,
)
from app.schemas.expense_schema import (
    ExpenseCreate,
    ExpenseUpdate,
)


class ExpenseService:

    def __init__(self):
        self.repository = ExpenseRepository()

    def create(
        self,
        db: Session,
        expense: ExpenseCreate
    ):
        return self.repository.create(
            db,
            expense
        )

    def get_all(
        self,
        db: Session
    ):
        return self.repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        expense_id: int
    ):
        return self.repository.get_by_id(
            db,
            expense_id
        )

    def update(
        self,
        db: Session,
        expense_id: int,
        expense: ExpenseUpdate
    ):
        return self.repository.update(
            db,
            expense_id,
            expense
        )

    def delete(
        self,
        db: Session,
        expense_id: int
    ):
        return self.repository.delete(
            db,
            expense_id
        )