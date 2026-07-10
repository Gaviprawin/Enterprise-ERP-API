from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.sales_schema import (
    SaleCreate,
    SaleResponse
)

from app.services.sales_service import service

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


@router.post(
    "/",
    response_model=SaleResponse,
    dependencies=[Depends(require_permission("sales:create"))]
)
def create_sale(
    request: SaleCreate,
    db: Session = Depends(get_db)
):
    return service.create_sale(db, request)


@router.get(
    "/",
    response_model=List[SaleResponse],
    dependencies=[Depends(require_permission("sales:view"))]
)
def get_sales(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{sale_id}",
    response_model=SaleResponse,
    dependencies=[Depends(require_permission("sales:view"))]
)
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        sale_id
    )


@router.delete(
    "/{sale_id}",
    dependencies=[Depends(require_permission("sales:delete"))]
)
def delete_sale(
    sale_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_sale(
        db,
        sale_id
    )