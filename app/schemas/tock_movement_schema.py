from datetime import date

from pydantic import BaseModel, ConfigDict


class StockMovementCreate(BaseModel):

    warehouse_id: int
    product_id: int
    movement_type: str
    quantity: int
    reference: str | None = None


class StockMovementResponse(BaseModel):

    id: int
    warehouse_id: int
    product_id: int
    movement_type: str
    quantity: int
    reference: str | None
    movement_date: date

    model_config = ConfigDict(
        from_attributes=True
    )