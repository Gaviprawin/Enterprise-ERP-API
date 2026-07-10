from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.warehouse_schema import (
    WarehouseCreate,
    WarehouseUpdate,
    WarehouseResponse
)

from app.services.warehouse_service import service

from app.dependencies.permission_dependency import require_permission

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"]
)


@router.post(
    "/",
    response_model=WarehouseResponse,
    dependencies=[Depends(require_permission("warehouse:create"))]
)
def create_warehouse(
    request: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[WarehouseResponse],
    dependencies=[Depends(require_permission("warehouse:view"))]
)
def get_all(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
    dependencies=[Depends(require_permission("warehouse:view"))]
)
def get_by_id(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        warehouse_id
    )


@router.put(
    "/{warehouse_id}",
    response_model=WarehouseResponse,
    dependencies=[Depends(require_permission("warehouse:update"))]
)
def update(
    warehouse_id: int,
    request: WarehouseUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        warehouse_id,
        request
    )


@router.delete(
    "/{warehouse_id}",
    dependencies=[Depends(require_permission("warehouse:delete"))]
)
def delete(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        warehouse_id
    )