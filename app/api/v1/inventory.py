from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.inventory_schema import (
    InventoryCreate,
    InventoryUpdate,
    InventoryResponse
)
from app.services.inventory_service import InventoryService


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)

service = InventoryService()


@router.post(
    "",
    response_model=InventoryResponse
)
def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        inventory
    )


@router.get(
    "",
    response_model=List[InventoryResponse]
)
def get_all_inventory(
    db: Session = Depends(get_db)
):

    return service.get_all(db)


@router.get(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def get_inventory_by_id(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        inventory_id
    )


@router.get(
    "/product/{product_id}",
    response_model=InventoryResponse
)
def get_inventory_by_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_product(
        db,
        product_id
    )


@router.put(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def update_inventory(
    inventory_id: int,
    inventory: InventoryUpdate,
    db: Session = Depends(get_db)
):

    return service.update(
        db,
        inventory_id,
        inventory
    )


@router.delete(
    "/{inventory_id}",
    response_model=InventoryResponse
)
def delete_inventory(
    inventory_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        inventory_id
    )