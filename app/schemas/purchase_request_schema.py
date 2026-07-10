from datetime import date
from typing import List

from pydantic import BaseModel, ConfigDict


# -------------------------------
# Purchase Request Item
# -------------------------------

class PurchaseRequestItemCreate(BaseModel):

    product_id: int
    quantity: int
    estimated_price: float


class PurchaseRequestItemResponse(BaseModel):

    id: int
    product_id: int
    quantity: int
    estimated_price: float
    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )


# -------------------------------
# Purchase Request
# -------------------------------

class PurchaseRequestCreate(BaseModel):

    request_no: str

    employee_id: int

    request_date: date

    priority: str = "MEDIUM"

    status: str = "PENDING"

    remarks: str | None = None

    items: List[PurchaseRequestItemCreate]


class PurchaseRequestUpdate(BaseModel):

    priority: str

    status: str

    remarks: str | None = None


class PurchaseRequestResponse(BaseModel):

    id: int

    request_no: str

    employee_id: int

    request_date: date

    priority: str

    status: str

    total_amount: float

    remarks: str | None = None

    items: List[PurchaseRequestItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )