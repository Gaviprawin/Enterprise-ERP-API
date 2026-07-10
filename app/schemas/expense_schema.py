from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ExpenseBase(BaseModel):
    company_id: int
    category: str
    amount: float
    expense_date: date
    payment_method: str
    reference_number: Optional[str] = None
    description: Optional[str] = None


class ExpenseCreate(ExpenseBase):
    pass


class ExpenseUpdate(BaseModel):
    company_id: Optional[int] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    expense_date: Optional[date] = None
    payment_method: Optional[str] = None
    reference_number: Optional[str] = None
    description: Optional[str] = None


class ExpenseResponse(ExpenseBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )