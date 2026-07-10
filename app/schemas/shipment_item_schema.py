from pydantic import BaseModel, ConfigDict
from pydantic import BaseModel


class ShipmentItemBase(BaseModel):

    shipment_id: int
    product_id: int
    quantity: int


class ShipmentItemCreate(ShipmentItemBase):
    pass


class ShipmentItemUpdate(BaseModel):

    shipment_id: int | None = None
    product_id: int | None = None
    quantity: int | None = None


class ShipmentItemResponse(ShipmentItemBase):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )



class ShipmentItemCreate(BaseModel):

    shipment_id: int

    sales_order_item_id: int

    product_id: int

    quantity: int

    shipped_quantity: int = 0

    unit_price: float

    total: float