from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ShipmentBase(BaseModel):

    shipment_number: str

    sales_order_id: int

    shipment_date: date

    expected_delivery: Optional[date] = None

    carrier: Optional[str] = None

    tracking_number: Optional[str] = None

    shipping_method: Optional[str] = None

    status: Optional[str] = "PENDING"

    remarks: Optional[str] = None


class ShipmentCreate(ShipmentBase):
    pass


class ShipmentUpdate(BaseModel):

    shipment_number: Optional[str] = None

    sales_order_id: Optional[int] = None

    shipment_date: Optional[date] = None

    expected_delivery: Optional[date] = None

    carrier: Optional[str] = None

    tracking_number: Optional[str] = None

    shipping_method: Optional[str] = None

    status: Optional[str] = None

    remarks: Optional[str] = None


class ShipmentResponse(ShipmentBase):

    id: int

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )