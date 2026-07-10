from sqlalchemy.orm import Session

from app.models.shipment_model import Shipment
from app.schemas.shipment_schema import (
    ShipmentCreate,
    ShipmentUpdate
)


class ShipmentRepository:

    def create(
        self,
        db: Session,
        shipment: ShipmentCreate
    ) -> Shipment:

        db_shipment = Shipment(
            **shipment.model_dump()
        )

        db.add(db_shipment)
        db.commit()
        db.refresh(db_shipment)

        return db_shipment

    def get_all(
        self,
        db: Session
    ) -> list[Shipment]:

        return (
            db.query(Shipment)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        shipment_id: int
    ) -> Shipment | None:

        return (
            db.query(Shipment)
            .filter(
                Shipment.id == shipment_id
            )
            .first()
        )

    def get_by_shipment_number(
        self,
        db: Session,
        shipment_number: str
    ) -> Shipment | None:

        return (
            db.query(Shipment)
            .filter(
                Shipment.shipment_number == shipment_number
            )
            .first()
        )

    def update(
        self,
        db: Session,
        db_shipment: Shipment,
        shipment: ShipmentUpdate
    ) -> Shipment:

        update_data = shipment.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_shipment,
                key,
                value
            )

        db.commit()
        db.refresh(db_shipment)

        return db_shipment

    def delete(
        self,
        db: Session,
        db_shipment: Shipment
    ) -> None:

        db.delete(db_shipment)
        db.commit()