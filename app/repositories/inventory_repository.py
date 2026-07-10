from sqlalchemy.orm import Session

from app.models.inventory_model import Inventory
from app.schemas.inventory_schema import (
    InventoryCreate,
    InventoryUpdate
)


class InventoryRepository:

    def create(
        self,
        db: Session,
        inventory: InventoryCreate
    ) -> Inventory:

        db_inventory = Inventory(
            **inventory.model_dump()
        )

        db.add(db_inventory)
        db.commit()
        db.refresh(db_inventory)

        return db_inventory

    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(Inventory)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        inventory_id: int
    ):

        return (
            db.query(Inventory)
            .filter(
                Inventory.id == inventory_id
            )
            .first()
        )

    def get_by_product(
        self,
        db: Session,
        product_id: int
    ):

        return (
            db.query(Inventory)
            .filter(
                Inventory.product_id == product_id
            )
            .first()
        )

    def get_by_warehouse(
        self,
        db: Session,
        warehouse_id: int
    ):

        return (
            db.query(Inventory)
            .filter(
                Inventory.warehouse_id == warehouse_id
            )
            .all()
        )

    def update(
        self,
        db: Session,
        db_inventory: Inventory,
        inventory: InventoryUpdate
    ) -> Inventory:

        update_data = inventory.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_inventory,
                key,
                value
            )

        db.commit()
        db.refresh(db_inventory)

        return db_inventory

    def delete(
        self,
        db: Session,
        db_inventory: Inventory
    ):

        db.delete(db_inventory)
        db.commit()

        return db_inventory