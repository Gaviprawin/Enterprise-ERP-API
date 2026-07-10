from datetime import datetime

from pydantic import BaseModel, ConfigDict


class StockMovementCreate(BaseModel):

    warehouse_id: int
    product_id: int
    movement_type: str
    quantity: int
    reference: str | None = None
    remarks: str | None = None


class StockMovementResponse(BaseModel):

    id: int
    warehouse_id: int
    product_id: int
    movement_type: str
    quantity: int
    reference: str | None
    remarks: str | None
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )