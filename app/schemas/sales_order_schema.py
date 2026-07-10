from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


# -----------------------------
# Create
# -----------------------------
class SalesOrderCreate(BaseModel):

    sales_order_number: str

    quotation_id: int

    customer_id: int

    order_date: date

    expected_delivery: Optional[date] = None

    subtotal: float

    discount: float = 0

    tax: float = 0

    total_amount: float

    currency: str = "INR"

    status: str = "PENDING"

    remarks: Optional[str] = None


# -----------------------------
# Update
# -----------------------------
class SalesOrderUpdate(BaseModel):

    sales_order_number: Optional[str] = None

    quotation_id: Optional[int] = None

    customer_id: Optional[int] = None

    order_date: Optional[date] = None

    expected_delivery: Optional[date] = None

    subtotal: Optional[float] = None

    discount: Optional[float] = None

    tax: Optional[float] = None

    total_amount: Optional[float] = None

    currency: Optional[str] = None

    status: Optional[str] = None

    remarks: Optional[str] = None


# -----------------------------
# Response
# -----------------------------
class SalesOrderResponse(BaseModel):

    id: int

    sales_order_number: str

    quotation_id: int

    customer_id: int

    order_date: date

    expected_delivery: Optional[date]

    subtotal: float

    discount: float

    tax: float

    total_amount: float

    currency: str

    status: str

    remarks: Optional[str]

    model_config = ConfigDict(from_attributes=True)