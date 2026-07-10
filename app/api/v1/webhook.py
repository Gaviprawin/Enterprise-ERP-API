from fastapi import APIRouter

from app.schemas.webhook_schema import (
    PaymentWebhook,
    ShipmentWebhook,
    InventoryWebhook
)

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"]
)


@router.post("/payment")
def payment_webhook(payload: PaymentWebhook):
    return {
        "message": "Payment webhook received",
        "data": payload
    }


@router.post("/shipment")
def shipment_webhook(payload: ShipmentWebhook):
    return {
        "message": "Shipment webhook received",
        "data": payload
    }


@router.post("/inventory")
def inventory_webhook(payload: InventoryWebhook):
    return {
        "message": "Inventory webhook received",
        "data": payload
    }