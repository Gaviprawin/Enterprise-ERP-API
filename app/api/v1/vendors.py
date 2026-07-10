from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.vendor_schema import (
    VendorCreate,
    VendorUpdate,
    VendorResponse
)

from app.services.vendor_service import service

from app.dependencies.permission_dependency import (
    require_permission
)

router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post(
    "/",
    response_model=VendorResponse,
    dependencies=[Depends(require_permission("vendor:create"))]
)
def create_vendor(
    request: VendorCreate,
    db: Session = Depends(get_db)
):
    return service.create_vendor(db, request)


@router.get(
    "/",
    response_model=List[VendorResponse],
    dependencies=[Depends(require_permission("vendor:view"))]
)
def get_vendors(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{vendor_id}",
    response_model=VendorResponse,
    dependencies=[Depends(require_permission("vendor:view"))]
)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        vendor_id
    )


@router.put(
    "/{vendor_id}",
    response_model=VendorResponse,
    dependencies=[Depends(require_permission("vendor:update"))]
)
def update_vendor(
    vendor_id: int,
    request: VendorUpdate,
    db: Session = Depends(get_db)
):
    return service.update_vendor(
        db,
        vendor_id,
        request
    )


@router.delete(
    "/{vendor_id}",
    dependencies=[Depends(require_permission("vendor:delete"))]
)
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_vendor(
        db,
        vendor_id
    )