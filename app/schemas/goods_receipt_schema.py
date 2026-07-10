from datetime import date
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


# =====================================================
# Goods Receipt Item
# =====================================================

class GoodsReceiptItemBase(BaseModel):

    product_id: int
    ordered_quantity: float
    received_quantity: float
    accepted_quantity: float
    rejected_quantity: float = 0
    unit_price: float


class GoodsReceiptItemCreate(GoodsReceiptItemBase):
    pass


class GoodsReceiptItemResponse(GoodsReceiptItemBase):

    id: int
    subtotal: float

    model_config = ConfigDict(
        from_attributes=True
    )


# =====================================================
# Goods Receipt
# =====================================================

class GoodsReceiptBase(BaseModel):

    grn_number: str
    purchase_order_id: int
    vendor_id: int
    received_date: date
    received_by: int
    status: str
    remarks: Optional[str] = None


class GoodsReceiptCreate(GoodsReceiptBase):

    items: List[GoodsReceiptItemCreate]


class GoodsReceiptResponse(GoodsReceiptBase):

    id: int
    total_amount: float

    items: List[GoodsReceiptItemResponse]

    model_config = ConfigDict(
        from_attributes=True
    )