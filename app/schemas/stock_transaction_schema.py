from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


# -----------------------------
# Create
# -----------------------------
class StockTransactionCreate(BaseModel):

    inventory_id: int
    product_id: int

    transaction_type: str
    # IN
    # OUT
    # ADJUSTMENT

    quantity: int

    reference_type: Optional[str] = None
    # PURCHASE
    # SALES
    # RETURN
    # ADJUSTMENT

    reference_id: Optional[int] = None

    remarks: Optional[str] = None


# -----------------------------
# Update
# -----------------------------
class StockTransactionUpdate(BaseModel):

    inventory_id: Optional[int] = None
    product_id: Optional[int] = None

    transaction_type: Optional[str] = None

    quantity: Optional[int] = None

    reference_type: Optional[str] = None

    reference_id: Optional[int] = None

    remarks: Optional[str] = None


# -----------------------------
# Response
# -----------------------------
class StockTransactionResponse(BaseModel):

    id: int

    inventory_id: int
    product_id: int

    transaction_type: str
    quantity: int

    reference_type: Optional[str]
    reference_id: Optional[int]

    remarks: Optional[str]

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)