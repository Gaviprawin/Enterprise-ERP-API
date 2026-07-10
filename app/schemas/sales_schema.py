from datetime import date
from typing import List

from pydantic import (
    BaseModel,
    ConfigDict
)


class SaleItemCreate(BaseModel):

    product_id: int
    quantity: int
    selling_price: float


class SaleItemResponse(BaseModel):

    id: int
    product_id: int
    quantity: int
    selling_price: float
    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )


class SaleCreate(BaseModel):

    customer_id: int
    invoice_no: str
    sale_date: date
    status: str = "PENDING"

    items: List[SaleItemCreate]


class SaleUpdate(BaseModel):

    customer_id: int
    invoice_no: str
    sale_date: date
    status: str

    items: List[SaleItemCreate]


class SaleResponse(BaseModel):

    id: int
    customer_id: int
    invoice_no: str
    sale_date: date
    total_amount: float
    status: str

    items: List[SaleItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )