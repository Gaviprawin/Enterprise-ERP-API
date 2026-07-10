from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


class SupplierPaymentBase(BaseModel):
    vendor_id: int
    purchase_id: int
    amount: float
    payment_method: str
    payment_date: date
    reference_number: Optional[str] = None
    remarks: Optional[str] = None


class SupplierPaymentCreate(SupplierPaymentBase):
    pass


class SupplierPaymentUpdate(BaseModel):
    vendor_id: Optional[int] = None
    purchase_id: Optional[int] = None
    amount: Optional[float] = None
    payment_method: Optional[str] = None
    payment_date: Optional[date] = None
    reference_number: Optional[str] = None
    remarks: Optional[str] = None


class SupplierPaymentResponse(SupplierPaymentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)