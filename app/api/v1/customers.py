from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from app.services.customer_service import service

from app.dependencies.permission_dependency import require_permission


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post(
    "/",
    response_model=CustomerResponse,
    dependencies=[Depends(require_permission("customer:create"))]
)
def create_customer(
    request: CustomerCreate,
    db: Session = Depends(get_db)
):
    return service.create_customer(db, request)


@router.get(
    "/",
    response_model=List[CustomerResponse],
    dependencies=[Depends(require_permission("customer:view"))]
)
def get_customers(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[Depends(require_permission("customer:view"))]
)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(db, customer_id)


@router.put(
    "/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[Depends(require_permission("customer:update"))]
)
def update_customer(
    customer_id: int,
    request: CustomerUpdate,
    db: Session = Depends(get_db)
):
    return service.update_customer(
        db,
        customer_id,
        request
    )


@router.delete(
    "/{customer_id}",
    dependencies=[Depends(require_permission("customer:delete"))]
)
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_customer(
        db,
        customer_id
    )