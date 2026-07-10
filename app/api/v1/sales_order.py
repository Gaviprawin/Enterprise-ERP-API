from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.sales_order_schema import (
    SalesOrderCreate,
    SalesOrderUpdate,
    SalesOrderResponse
)

from app.services.sales_order_service import service


router = APIRouter(
    prefix="/sales-orders",
    tags=["Sales Orders"]
)


@router.post(
    "",
    response_model=SalesOrderResponse
)
def create_sales_order(
    request: SalesOrderCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        request
    )


@router.get(
    "",
    response_model=List[SalesOrderResponse]
)
def get_all_sales_orders(
    db: Session = Depends(get_db)
):

    return service.get_all(db)


@router.get(
    "/{sales_order_id}",
    response_model=SalesOrderResponse
)
def get_sales_order(
    sales_order_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        sales_order_id
    )


@router.put(
    "/{sales_order_id}",
    response_model=SalesOrderResponse
)
def update_sales_order(
    sales_order_id: int,
    request: SalesOrderUpdate,
    db: Session = Depends(get_db)
):

    return service.update(
        db,
        sales_order_id,
        request
    )


@router.delete(
    "/{sales_order_id}"
)
def delete_sales_order(
    sales_order_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        sales_order_id
    )