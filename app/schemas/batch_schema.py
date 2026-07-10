from datetime import date

from pydantic import BaseModel, ConfigDict


class BatchCreate(BaseModel):

    product_id: int
    warehouse_id: int
    batch_number: str
    manufacture_date: date
    expiry_date: date
    quantity: int


class BatchUpdate(BaseModel):

    product_id: int
    warehouse_id: int
    batch_number: str
    manufacture_date: date
    expiry_date: date
    quantity: int


class BatchResponse(BaseModel):

    id: int
    product_id: int
    warehouse_id: int
    batch_number: str
    manufacture_date: date
    expiry_date: date
    quantity: int

    model_config = ConfigDict(
        from_attributes=True
    )