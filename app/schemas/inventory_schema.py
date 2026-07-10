from datetime import datetime

from pydantic import BaseModel, ConfigDict


class InventoryBase(BaseModel):

    product_id: int
    warehouse_id: int
    quantity: int
    reserved_quantity: int = 0
    available_quantity: int = 0
    reorder_level: int = 10
    average_cost: float = 0.0
    status: str = "IN_STOCK"


class InventoryCreate(InventoryBase):
    pass


class InventoryUpdate(BaseModel):

    product_id: int | None = None
    warehouse_id: int | None = None
    quantity: int | None = None
    reserved_quantity: int | None = None
    available_quantity: int | None = None
    reorder_level: int | None = None
    average_cost: float | None = None
    status: str | None = None


class InventoryResponse(InventoryBase):

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )