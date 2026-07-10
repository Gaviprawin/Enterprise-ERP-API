from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class CustomerPaymentBase(BaseModel):
    customer_id: int
    sale_id: int
    amount: float
    payment_method: str
    payment_date: date = date.today()
    reference_number: Optional[str] = None
    remarks: Optional[str] = None


class CustomerPaymentCreate(CustomerPaymentBase):
    pass


class CustomerPaymentUpdate(BaseModel):
    customer_id: Optional[int] = None
    sale_id: Optional[int] = None
    amount: Optional[float] = None
    payment_method: Optional[str] = None
    payment_date: Optional[date] = None
    reference_number: Optional[str] = None
    remarks: Optional[str] = None


class CustomerPaymentResponse(CustomerPaymentBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)