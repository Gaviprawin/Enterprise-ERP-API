from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.dependencies.permission_dependency import require_permission

from app.schemas.inventory_reconciliation_schema import (
    InventoryReconciliationCreate,
    InventoryReconciliationUpdate,
    InventoryReconciliationResponse
)

from app.services.inventory_reconciliation_service import service

router = APIRouter(
    prefix="/inventory-reconciliations",
    tags=["Inventory Reconciliation"]
)


@router.post(
    "/",
    response_model=InventoryReconciliationResponse,
    dependencies=[
        Depends(
            require_permission("inventory:create")
        )
    ]
)
def create(
    request: InventoryReconciliationCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[
        InventoryReconciliationResponse
    ],
    dependencies=[
        Depends(
            require_permission("inventory:view")
        )
    ]
)
def get_all(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{reconciliation_id}",
    response_model=InventoryReconciliationResponse,
    dependencies=[
        Depends(
            require_permission("inventory:view")
        )
    ]
)
def get_by_id(
    reconciliation_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        reconciliation_id
    )


@router.put(
    "/{reconciliation_id}",
    response_model=InventoryReconciliationResponse,
    dependencies=[
        Depends(
            require_permission("inventory:update")
        )
    ]
)
def update(
    reconciliation_id: int,
    request: InventoryReconciliationUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        reconciliation_id,
        request
    )


@router.delete(
    "/{reconciliation_id}",
    dependencies=[
        Depends(
            require_permission("inventory:delete")
        )
    ]
)
def delete(
    reconciliation_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        reconciliation_id
    )