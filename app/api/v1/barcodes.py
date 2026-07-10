from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.barcode_schema import (
    BarcodeCreate,
    BarcodeUpdate,
    BarcodeResponse
)

from app.services.barcode_service import service

router = APIRouter(
    prefix="/barcodes",
    tags=["Barcodes"]
)


@router.post(
    "/",
    response_model=BarcodeResponse,
    dependencies=[Depends(require_permission("barcode:create"))]
)
def create_barcode(
    request: BarcodeCreate,
    db: Session = Depends(get_db)
):
    return service.create(db, request)


@router.get(
    "/",
    response_model=List[BarcodeResponse],
    dependencies=[Depends(require_permission("barcode:view"))]
)
def get_barcodes(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{barcode_id}",
    response_model=BarcodeResponse,
    dependencies=[Depends(require_permission("barcode:view"))]
)
def get_barcode(
    barcode_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(db, barcode_id)


@router.put(
    "/{barcode_id}",
    response_model=BarcodeResponse,
    dependencies=[Depends(require_permission("barcode:update"))]
)
def update_barcode(
    barcode_id: int,
    request: BarcodeUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        barcode_id,
        request
    )


@router.delete(
    "/{barcode_id}",
    dependencies=[Depends(require_permission("barcode:delete"))]
)
def delete_barcode(
    barcode_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        barcode_id
    )