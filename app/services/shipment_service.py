from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.sales_order_model import SalesOrder
from app.models.shipment_model import Shipment

from app.repositories.shipment_repository import ShipmentRepository

from app.schemas.shipment_schema import (
    ShipmentCreate,
    ShipmentUpdate
)


class ShipmentService:

    def __init__(self):
        self.repository = ShipmentRepository()

    def create(
        self,
        db: Session,
        shipment: ShipmentCreate
    ) -> Shipment:

        existing = self.repository.get_by_shipment_number(
            db,
            shipment.shipment_number
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Shipment Number already exists."
            )

        sales_order = (
            db.query(SalesOrder)
            .filter(
                SalesOrder.id == shipment.sales_order_id
            )
            .first()
        )

        if not sales_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sales Order not found."
            )

        return self.repository.create(
            db,
            shipment
        )

    def get_all(
        self,
        db: Session
    ):

        return self.repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        shipment_id: int
    ) -> Shipment:

        shipment = self.repository.get_by_id(
            db,
            shipment_id
        )

        if not shipment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment not found."
            )

        return shipment

    def update(
        self,
        db: Session,
        shipment_id: int,
        shipment: ShipmentUpdate
    ) -> Shipment:

        db_shipment = self.repository.get_by_id(
            db,
            shipment_id
        )

        if not db_shipment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment not found."
            )

        if shipment.shipment_number:

            existing = self.repository.get_by_shipment_number(
                db,
                shipment.shipment_number
            )

            if (
                existing
                and existing.id != shipment_id
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Shipment Number already exists."
                )

        if shipment.sales_order_id:

            sales_order = (
                db.query(SalesOrder)
                .filter(
                    SalesOrder.id == shipment.sales_order_id
                )
                .first()
            )

            if not sales_order:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Sales Order not found."
                )

        return self.repository.update(
            db,
            db_shipment,
            shipment
        )

    def delete(
        self,
        db: Session,
        shipment_id: int
    ):

        shipment = self.repository.get_by_id(
            db,
            shipment_id
        )

        if not shipment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Shipment not found."
            )

        self.repository.delete(
            db,
            shipment
        )

        return {
            "message": "Shipment deleted successfully."
        }