from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse
)

from app.services.category_service import service

from app.dependencies.permission_dependency import require_permission


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "/",
    response_model=CategoryResponse,
    dependencies=[Depends(require_permission("category:create"))]
)
def create_category(
    request: CategoryCreate,
    db: Session = Depends(get_db)
):
    return service.create_category(db, request)


@router.get(
    "/",
    response_model=List[CategoryResponse],
    dependencies=[Depends(require_permission("category:view"))]
)
def get_categories(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[Depends(require_permission("category:view"))]
)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        category_id
    )


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[Depends(require_permission("category:update"))]
)
def update_category(
    category_id: int,
    request: CategoryUpdate,
    db: Session = Depends(get_db)
):
    return service.update_category(
        db,
        category_id,
        request
    )


@router.delete(
    "/{category_id}",
    dependencies=[Depends(require_permission("category:delete"))]
)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_category(
        db,
        category_id
    )