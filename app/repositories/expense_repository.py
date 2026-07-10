from sqlalchemy.orm import Session

from app.models.expense_model import Expense
from app.schemas.expense_schema import (
    ExpenseCreate,
    ExpenseUpdate,
)


class ExpenseRepository:

    def create(
        self,
        db: Session,
        expense: ExpenseCreate
    ):
        db_expense = Expense(
            **expense.model_dump()
        )

        db.add(db_expense)
        db.commit()
        db.refresh(db_expense)

        return db_expense

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(Expense)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        expense_id: int
    ):
        return (
            db.query(Expense)
            .filter(
                Expense.id == expense_id
            )
            .first()
        )

    def update(
        self,
        db: Session,
        expense_id: int,
        expense: ExpenseUpdate
    ):
        db_expense = self.get_by_id(
            db,
            expense_id
        )

        if not db_expense:
            return None

        update_data = expense.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_expense,
                key,
                value
            )

        db.commit()
        db.refresh(db_expense)

        return db_expense

    def delete(
        self,
        db: Session,
        expense_id: int
    ):
        db_expense = self.get_by_id(
            db,
            expense_id
        )

        if not db_expense:
            return None

        db.delete(db_expense)
        db.commit()

        return db_expense