from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


# -------------------------
# Create
# -------------------------

class SalesQuotationCreate(BaseModel):

    quotation_number: str

    customer_id: int

    quotation_date: date

    valid_until: date

    subtotal: float

    discount: float = 0

    tax: float = 0

    total_amount: float

    status: str = "DRAFT"

    remarks: Optional[str] = None


# -------------------------
# Update
# -------------------------

class SalesQuotationUpdate(BaseModel):

    customer_id: Optional[int] = None

    quotation_date: Optional[date] = None

    valid_until: Optional[date] = None

    subtotal: Optional[float] = None

    discount: Optional[float] = None

    tax: Optional[float] = None

    total_amount: Optional[float] = None

    status: Optional[str] = None

    remarks: Optional[str] = None


# -------------------------
# Response
# -------------------------

class SalesQuotationResponse(BaseModel):

    id: int

    quotation_number: str

    customer_id: int

    quotation_date: date

    valid_until: date

    subtotal: float

    discount: float

    tax: float

    total_amount: float

    status: str

    remarks: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )