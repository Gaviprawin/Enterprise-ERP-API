from pydantic import BaseModel


class PaymentWebhook(BaseModel):
    payment_id: int
    amount: float
    status: str


class ShipmentWebhook(BaseModel):
    shipment_id: int
    status: str


class InventoryWebhook(BaseModel):
    product_id: int
    quantity: int