from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.shipment_schema import (
    ShipmentCreate,
    ShipmentUpdate,
    ShipmentResponse
)

from app.services.shipment_service import (
    ShipmentService
)


router = APIRouter(
    prefix="/shipments",
    tags=["Shipments"]
)

service = ShipmentService()


@router.post(
    "",
    response_model=ShipmentResponse
)
def create_shipment(
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        shipment
    )


@router.get(
    "",
    response_model=List[ShipmentResponse]
)
def get_all_shipments(
    db: Session = Depends(get_db)
):

    return service.get_all(db)


@router.get(
    "/{shipment_id}",
    response_model=ShipmentResponse
)
def get_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        shipment_id
    )


@router.put(
    "/{shipment_id}",
    response_model=ShipmentResponse
)
def update_shipment(
    shipment_id: int,
    shipment: ShipmentUpdate,
    db: Session = Depends(get_db)
):

    return service.update(
        db,
        shipment_id,
        shipment
    )


@router.delete(
    "/{shipment_id}"
)
def delete_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        shipment_id
    )