from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.shipment_item_schema import (
    ShipmentItemCreate,
    ShipmentItemUpdate,
    ShipmentItemResponse
)

from app.services.shipment_item_service import (
    ShipmentItemService
)


router = APIRouter(
    prefix="/shipment-items",
    tags=["Shipment Items"]
)

service = ShipmentItemService()


@router.post(
    "",
    response_model=ShipmentItemResponse
)
def create_shipment_item(
    shipment_item: ShipmentItemCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db=db,
        shipment_item=shipment_item
    )


@router.get(
    "",
    response_model=List[ShipmentItemResponse]
)
def get_all_shipment_items(
    db: Session = Depends(get_db)
):

    return service.get_all(db)


@router.get(
    "/{shipment_item_id}",
    response_model=ShipmentItemResponse
)
def get_shipment_item(
    shipment_item_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db=db,
        shipment_item_id=shipment_item_id
    )


@router.get(
    "/shipment/{shipment_id}",
    response_model=List[ShipmentItemResponse]
)
def get_items_by_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_shipment(
        db=db,
        shipment_id=shipment_id
    )


@router.put(
    "/{shipment_item_id}",
    response_model=ShipmentItemResponse
)
def update_shipment_item(
    shipment_item_id: int,
    shipment_item: ShipmentItemUpdate,
    db: Session = Depends(get_db)
):

    return service.update(
        db=db,
        shipment_item_id=shipment_item_id,
        shipment_item=shipment_item
    )


@router.delete(
    "/{shipment_item_id}"
)
def delete_shipment_item(
    shipment_item_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db=db,
        shipment_item_id=shipment_item_id
    )