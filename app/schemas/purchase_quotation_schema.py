from datetime import date
from typing import List

from pydantic import BaseModel


# ==========================================================
# Purchase Quotation Item
# ==========================================================

class PurchaseQuotationItemCreate(BaseModel):
    product_id: int
    quantity: int
    quoted_price: float


class PurchaseQuotationItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    quoted_price: float
    subtotal: float

    class Config:
        from_attributes = True


# ==========================================================
# Purchase Quotation
# ==========================================================

class PurchaseQuotationCreate(BaseModel):
    quotation_no: str
    vendor_id: int
    quotation_date: date
    validity_date: date
    status: str
    remarks: str | None = None
    request_id: int
    items: List[PurchaseQuotationItemCreate]


class PurchaseQuotationResponse(BaseModel):
    id: int
    quotation_no: str
    vendor_id: int
    quotation_date: date
    validity_date: date
    total_amount: float
    status: str
    remarks: str | None = None
    request_id: int
    items: List[PurchaseQuotationItemResponse]

    class Config:
        from_attributes = True