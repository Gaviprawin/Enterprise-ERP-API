from datetime import date
from typing import List

from pydantic import BaseModel, ConfigDict


class PurchaseItemCreate(BaseModel):
    product_id: int
    quantity: int
    purchase_price: float


class PurchaseItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    purchase_price: float
    subtotal: float

    model_config = ConfigDict(from_attributes=True)


class PurchaseCreate(BaseModel):
    vendor_id: int
    invoice_no: str
    purchase_date: date
    status: str = "PENDING"

    items: List[PurchaseItemCreate]


class PurchaseUpdate(BaseModel):
    vendor_id: int
    invoice_no: str
    purchase_date: date
    status: str

    items: List[PurchaseItemCreate]


class PurchaseResponse(BaseModel):
    id: int
    vendor_id: int
    invoice_no: str
    purchase_date: date
    total_amount: float
    status: str

    items: List[PurchaseItemResponse]

    model_config = ConfigDict(from_attributes=True)