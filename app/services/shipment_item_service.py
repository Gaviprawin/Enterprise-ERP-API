from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.shipment_item_repository import ShipmentItemRepository
from app.schemas.shipment_item_schema import (
    ShipmentItemCreate,
    ShipmentItemUpdate,
)


class ShipmentItemService:

    def __init__(self):
        self.repository = ShipmentItemRepository()

    # ----------------------------
    # Create Shipment Item
    # ----------------------------
    def create(
        self,
        db: Session,
        shipment_item: ShipmentItemCreate
    ):
        return self.repository.create(
            db=db,
            shipment_item=shipment_item
        )

    # ----------------------------
    # Get All Shipment Items
    # ----------------------------
    def get_all(
        self,
        db: Session
    ):
        return self.repository.get_all(db)

    # ----------------------------
    # Get Shipment Item By ID
    # ----------------------------
    def get_by_id(
        self,
        db: Session,
        shipment_item_id: int
    ):
        item = self.repository.get_by_id(
            db,
            shipment_item_id
        )

        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment Item not found"
            )

        return item

    # ----------------------------
    # Get By Shipment
    # ----------------------------
    def get_by_shipment(
        self,
        db: Session,
        shipment_id: int
    ):
        return self.repository.get_by_shipment(
            db,
            shipment_id
        )

    # ----------------------------
    # Update Shipment Item
    # ----------------------------
    def update(
        self,
        db: Session,
        shipment_item_id: int,
        shipment_item: ShipmentItemUpdate
    ):
        existing = self.repository.get_by_id(
            db,
            shipment_item_id
        )

        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment Item not found"
            )

        return self.repository.update(
            db=db,
            db_item=existing,
            shipment_item=shipment_item
        )

    # ----------------------------
    # Delete Shipment Item
    # ----------------------------
    def delete(
        self,
        db: Session,
        shipment_item_id: int
    ):
        existing = self.repository.get_by_id(
            db,
            shipment_item_id
        )

        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment Item not found"
            )

        self.repository.delete(
            db=db,
            db_item=existing
        )

        return {
            "message": "Shipment Item deleted successfully"
        }