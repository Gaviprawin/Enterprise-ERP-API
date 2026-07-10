from datetime import datetime

from pydantic import BaseModel, ConfigDict


class InventoryReconciliationCreate(BaseModel):
    warehouse_id: int
    product_id: int
    physical_quantity: int
    remarks: str


class InventoryReconciliationUpdate(BaseModel):
    physical_quantity: int
    remarks: str


class InventoryReconciliationResponse(BaseModel):
    id: int
    warehouse_id: int
    product_id: int
    system_quantity: int
    physical_quantity: int
    difference: int
    remarks: str
    reconciled_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )