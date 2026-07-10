from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.dependencies.permission_dependency import require_permission

from app.schemas.stock_movement_schema import (
    StockMovementCreate,
    StockMovementResponse
)

from app.services.stock_movement_service import service


router = APIRouter(
    prefix="/stock-movements",
    tags=["Stock Movements"]
)


@router.post(
    "/",
    response_model=StockMovementResponse,
    dependencies=[Depends(require_permission("stock_movement:create"))]
)
def create_stock_movement(
    request: StockMovementCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[StockMovementResponse],
    dependencies=[Depends(require_permission("stock_movement:view"))]
)
def get_all_stock_movements(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{movement_id}",
    response_model=StockMovementResponse,
    dependencies=[Depends(require_permission("stock_movement:view"))]
)
def get_stock_movement(
    movement_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        movement_id
    )


@router.delete(
    "/{movement_id}",
    dependencies=[Depends(require_permission("stock_movement:delete"))]
)
def delete_stock_movement(
    movement_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        movement_id
    )