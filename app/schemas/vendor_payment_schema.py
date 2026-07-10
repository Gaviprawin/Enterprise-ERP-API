from datetime import date
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


# -----------------------------
# Base Schema
# -----------------------------

class VendorPaymentBase(BaseModel):

    payment_number: str = Field(
        ...,
        max_length=50
    )

    purchase_order_id: int

    vendor_id: int

    payment_date: date

    payment_method: str = Field(
        ...,
        max_length=50
    )

    reference_number: Optional[str] = Field(
        default=None,
        max_length=100
    )

    amount: float = Field(
        ...,
        gt=0
    )

    currency: str = Field(
        default="INR",
        max_length=10
    )

    payment_status: str = Field(
        default="PENDING",
        max_length=30
    )

    remarks: Optional[str] = Field(
        default=None,
        max_length=500
    )


# -----------------------------
# Create Schema
# -----------------------------

class VendorPaymentCreate(VendorPaymentBase):
    pass


# -----------------------------
# Update Schema
# -----------------------------

class VendorPaymentUpdate(BaseModel):

    payment_number: Optional[str] = None

    purchase_order_id: Optional[int] = None

    vendor_id: Optional[int] = None

    payment_date: Optional[date] = None

    payment_method: Optional[str] = None

    reference_number: Optional[str] = None

    amount: Optional[float] = Field(
        default=None,
        gt=0
    )

    currency: Optional[str] = None

    payment_status: Optional[str] = None

    remarks: Optional[str] = None


# -----------------------------
# Response Schema
# -----------------------------

class VendorPaymentResponse(VendorPaymentBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )