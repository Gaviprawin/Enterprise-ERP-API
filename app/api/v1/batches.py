from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.batch_schema import (
    BatchCreate,
    BatchUpdate,
    BatchResponse
)

from app.services.batch_service import service

router = APIRouter(
    prefix="/batches",
    tags=["Batches"]
)


@router.post(
    "/",
    response_model=BatchResponse,
    dependencies=[Depends(require_permission("batch:create"))]
)
def create_batch(
    request: BatchCreate,
    db: Session = Depends(get_db)
):
    return service.create(db, request)


@router.get(
    "/",
    response_model=List[BatchResponse],
    dependencies=[Depends(require_permission("batch:view"))]
)
def get_batches(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{batch_id}",
    response_model=BatchResponse,
    dependencies=[Depends(require_permission("batch:view"))]
)
def get_batch(
    batch_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(db, batch_id)


@router.put(
    "/{batch_id}",
    response_model=BatchResponse,
    dependencies=[Depends(require_permission("batch:update"))]
)
def update_batch(
    batch_id: int,
    request: BatchUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        batch_id,
        request
    )


@router.delete(
    "/{batch_id}",
    dependencies=[Depends(require_permission("batch:delete"))]
)
def delete_batch(
    batch_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        batch_id
    )