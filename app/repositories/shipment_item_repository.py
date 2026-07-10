from sqlalchemy.orm import Session

from app.models.shipment_item_model import ShipmentItem

from app.schemas.shipment_item_schema import (
    ShipmentItemCreate,
    ShipmentItemUpdate
)


class ShipmentItemRepository:

    def create(
        self,
        db: Session,
        shipment_item: ShipmentItemCreate
    ) -> ShipmentItem:

        db_item = ShipmentItem(
            **shipment_item.model_dump()
        )

        db.add(db_item)
        db.commit()
        db.refresh(db_item)

        return db_item

    def get_all(
        self,
        db: Session
    ) -> list[ShipmentItem]:

        return (
            db.query(ShipmentItem)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        shipment_item_id: int
    ) -> ShipmentItem | None:

        return (
            db.query(ShipmentItem)
            .filter(
                ShipmentItem.id == shipment_item_id
            )
            .first()
        )

    def get_by_shipment(
        self,
        db: Session,
        shipment_id: int
    ) -> list[ShipmentItem]:

        return (
            db.query(ShipmentItem)
            .filter(
                ShipmentItem.shipment_id == shipment_id
            )
            .all()
        )

    def update(
        self,
        db: Session,
        db_item: ShipmentItem,
        shipment_item: ShipmentItemUpdate
    ) -> ShipmentItem:

        update_data = shipment_item.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_item,
                key,
                value
            )

        db.commit()
        db.refresh(db_item)

        return db_item

    def delete(
        self,
        db: Session,
        db_item: ShipmentItem
    ) -> None:

        db.delete(db_item)
        db.commit()