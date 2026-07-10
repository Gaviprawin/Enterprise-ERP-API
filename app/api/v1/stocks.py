from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.warehouse_product_schema import (
    WarehouseProductCreate,
    WarehouseProductResponse
)

from app.services.warehouse_product_service import service

from app.dependencies.permission_dependency import require_permission


router = APIRouter(
    prefix="/stocks",
    tags=["Warehouse Stock"]
)


@router.post(
    "/",
    response_model=WarehouseProductResponse,
    dependencies=[Depends(require_permission("stock:create"))]
)
def create_stock(
    request: WarehouseProductCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[WarehouseProductResponse],
    dependencies=[Depends(require_permission("stock:view"))]
)
def get_all(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{stock_id}",
    response_model=WarehouseProductResponse,
    dependencies=[Depends(require_permission("stock:view"))]
)
def get_by_id(
    stock_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        stock_id
    )


@router.delete(
    "/{stock_id}",
    dependencies=[Depends(require_permission("stock:update"))]
)
def delete(
    stock_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        stock_id
    )