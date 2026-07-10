from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.inventory_repository import InventoryRepository
from app.schemas.inventory_schema import (
    InventoryCreate,
    InventoryUpdate
)


class InventoryService:

    def __init__(self):
        self.repository = InventoryRepository()

    def create(
        self,
        db: Session,
        inventory: InventoryCreate
    ):

        existing = self.repository.get_by_product(
            db,
            inventory.product_id
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Inventory already exists for this product."
            )

        inventory.available_quantity = (
            inventory.quantity -
            inventory.reserved_quantity
        )

        if inventory.available_quantity <= 0:
            inventory.status = "OUT_OF_STOCK"

        elif inventory.available_quantity <= inventory.reorder_level:
            inventory.status = "LOW_STOCK"

        else:
            inventory.status = "IN_STOCK"

        return self.repository.create(
            db,
            inventory
        )

    def get_all(
        self,
        db: Session
    ):

        return self.repository.get_all(db)

    def get_by_id(
        self,
        db: Session,
        inventory_id: int
    ):

        inventory = self.repository.get_by_id(
            db,
            inventory_id
        )

        if not inventory:
            raise HTTPException(
                status_code=404,
                detail="Inventory not found."
            )

        return inventory

    def get_by_product(
        self,
        db: Session,
        product_id: int
    ):

        inventory = self.repository.get_by_product(
            db,
            product_id
        )

        if not inventory:
            raise HTTPException(
                status_code=404,
                detail="Inventory not found."
            )

        return inventory

    def update(
        self,
        db: Session,
        inventory_id: int,
        inventory: InventoryUpdate
    ):

        db_inventory = self.repository.get_by_id(
            db,
            inventory_id
        )

        if not db_inventory:
            raise HTTPException(
                status_code=404,
                detail="Inventory not found."
            )

        update_data = inventory.model_dump(
            exclude_unset=True
        )

        quantity = update_data.get(
            "quantity",
            db_inventory.quantity
        )

        reserved_quantity = update_data.get(
            "reserved_quantity",
            db_inventory.reserved_quantity
        )

        available_quantity = quantity - reserved_quantity

        update_data["available_quantity"] = available_quantity

        reorder_level = update_data.get(
            "reorder_level",
            db_inventory.reorder_level
        )

        if available_quantity <= 0:
            update_data["status"] = "OUT_OF_STOCK"

        elif available_quantity <= reorder_level:
            update_data["status"] = "LOW_STOCK"

        else:
            update_data["status"] = "IN_STOCK"

        inventory = InventoryUpdate(
            **update_data
        )

        return self.repository.update(
            db,
            db_inventory,
            inventory
        )

    def delete(
        self,
        db: Session,
        inventory_id: int
    ):

        db_inventory = self.repository.get_by_id(
            db,
            inventory_id
        )

        if not db_inventory:
            raise HTTPException(
                status_code=404,
                detail="Inventory not found."
            )

        return self.repository.delete(
            db,
            db_inventory
        )