from datetime import date
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


# ---------------------------------------------------
# Purchase Order Item
# ---------------------------------------------------

class PurchaseOrderItemBase(BaseModel):

    product_id: int
    quantity: float
    unit_price: float


class PurchaseOrderItemCreate(PurchaseOrderItemBase):
    pass


class PurchaseOrderItemResponse(PurchaseOrderItemBase):

    id: int
    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )


# ---------------------------------------------------
# Purchase Order
# ---------------------------------------------------

class PurchaseOrderBase(BaseModel):

    po_number: str
    quotation_id: int
    vendor_id: int
    order_date: date
    expected_delivery: date
    status: str
    remarks: Optional[str] = None


class PurchaseOrderCreate(PurchaseOrderBase):

    items: List[PurchaseOrderItemCreate]


class PurchaseOrderResponse(PurchaseOrderBase):

    id: int
    total_amount: float

    items: List[PurchaseOrderItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )