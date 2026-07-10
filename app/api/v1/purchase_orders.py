from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.purchase_order_schema import (
    PurchaseOrderCreate,
    PurchaseOrderResponse
)

from app.services.purchase_order_service import service


router = APIRouter(
    prefix="/purchase-orders",
    tags=["Purchase Orders"]
)


# ---------------------------------------------------------
# Create Purchase Order
# ---------------------------------------------------------

@router.post(
    "/",
    response_model=PurchaseOrderResponse
)
def create_purchase_order(
    request: PurchaseOrderCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


# ---------------------------------------------------------
# Get All Purchase Orders
# ---------------------------------------------------------

@router.get(
    "/",
    response_model=List[PurchaseOrderResponse]
)
def get_purchase_orders(
    db: Session = Depends(get_db)
):
    return service.get_all(
        db
    )


# ---------------------------------------------------------
# Get Purchase Order By ID
# ---------------------------------------------------------

@router.get(
    "/{purchase_order_id}",
    response_model=PurchaseOrderResponse
)
def get_purchase_order(
    purchase_order_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        purchase_order_id
    )


# ---------------------------------------------------------
# Delete Purchase Order
# ---------------------------------------------------------

@router.delete(
    "/{purchase_order_id}"
)
def delete_purchase_order(
    purchase_order_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        purchase_order_id
    )