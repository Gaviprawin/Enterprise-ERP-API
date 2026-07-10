from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.purchase_request_schema import (
    PurchaseRequestCreate,
    PurchaseRequestUpdate,
    PurchaseRequestResponse
)

from app.services.purchase_request_service import service

router = APIRouter(
    prefix="/purchase-requests",
    tags=["Purchase Requests"]
)


@router.post(
    "/",
    response_model=PurchaseRequestResponse,
    dependencies=[Depends(require_permission("purchase_request:create"))]
)
def create_purchase_request(
    request: PurchaseRequestCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[PurchaseRequestResponse],
    dependencies=[Depends(require_permission("purchase_request:view"))]
)
def get_all_purchase_requests(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{request_id}",
    response_model=PurchaseRequestResponse,
    dependencies=[Depends(require_permission("purchase_request:view"))]
)
def get_purchase_request(
    request_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        request_id
    )


@router.put(
    "/{request_id}",
    response_model=PurchaseRequestResponse,
    dependencies=[Depends(require_permission("purchase_request:update"))]
)
def update_purchase_request(
    request_id: int,
    request: PurchaseRequestUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        request_id,
        request
    )


@router.delete(
    "/{request_id}",
    dependencies=[Depends(require_permission("purchase_request:delete"))]
)
def delete_purchase_request(
    request_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        request_id
    )