from pydantic import BaseModel, ConfigDict


class WarehouseProductCreate(BaseModel):

    warehouse_id: int
    product_id: int
    quantity: int


class WarehouseProductResponse(BaseModel):

    id: int
    warehouse_id: int
    product_id: int
    quantity: int

    model_config = ConfigDict(
        from_attributes=True
    )