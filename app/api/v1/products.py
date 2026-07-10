from typing import List
from fastapi import Request

from app.core.rate_limiter import limiter
from app.core.input_validator import contains_xss
from app.core.security_exception import SecurityException

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from app.services.product_service import service

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "/",
    response_model=ProductResponse,
    dependencies=[Depends(require_permission("product:create"))]
)
def create_product(
    request: ProductCreate,
    db: Session = Depends(get_db)
):
    
    if contains_xss(request.name):
        raise SecurityException("Invalid input detected")
    
    return service.create_product(db, request)


@router.get(
    "/",
    response_model=List[ProductResponse],
    dependencies=[Depends(require_permission("product:view"))]
)
@limiter.limit("20/minute")
def get_products(
    request: Request,
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    dependencies=[Depends(require_permission("product:view"))]
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(db, product_id)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    dependencies=[Depends(require_permission("product:update"))]
)
def update_product(
    product_id: int,
    request: ProductUpdate,
    db: Session = Depends(get_db)
):
    return service.update_product(
        db,
        product_id,
        request
    )


@router.delete(
    "/{product_id}",
    dependencies=[Depends(require_permission("product:delete"))]
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_product(
        db,
        product_id
    )