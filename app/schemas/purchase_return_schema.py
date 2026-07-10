from datetime import date
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


# =====================================================
# Purchase Return Item
# =====================================================

class PurchaseReturnItemBase(BaseModel):

    product_id: int
    quantity: float
    unit_price: float
    reason: Optional[str] = None


class PurchaseReturnItemCreate(PurchaseReturnItemBase):
    pass


class PurchaseReturnItemResponse(PurchaseReturnItemBase):

    id: int
    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )


# =====================================================
# Purchase Return
# =====================================================

class PurchaseReturnBase(BaseModel):

    return_number: str
    goods_receipt_id: int
    vendor_id: int
    return_date: date
    reason: Optional[str] = None
    status: str
    remarks: Optional[str] = None


class PurchaseReturnCreate(PurchaseReturnBase):

    items: List[PurchaseReturnItemCreate]


class PurchaseReturnResponse(PurchaseReturnBase):

    id: int
    total_amount: float
    items: List[PurchaseReturnItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )