from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.purchase_schema import (
    PurchaseCreate,
    # PurchaseUpdate,
    PurchaseResponse
)
from app.services.purchase_service import service
from app.dependencies.permission_dependency import require_permission

router = APIRouter(
    prefix="/purchases",
    tags=["Purchases"]
)


@router.post(
    "/",
    response_model=PurchaseResponse,
    dependencies=[Depends(require_permission("purchase:create"))]
)
def create_purchase(
    request: PurchaseCreate,
    db: Session = Depends(get_db)
):
    return service.create_purchase(db, request)


@router.get(
    "/",
    response_model=List[PurchaseResponse],
    dependencies=[Depends(require_permission("purchase:view"))]
)
def get_purchases(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{purchase_id}",
    response_model=PurchaseResponse,
    dependencies=[Depends(require_permission("purchase:view"))]
)
def get_purchase(
    purchase_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(db, purchase_id)


# @router.put(
#     "/{purchase_id}",
#     response_model=PurchaseResponse,
#     dependencies=[Depends(require_permission("purchase:update"))]
# )
# def update_purchase(
#     purchase_id: int,
#     request: PurchaseUpdate,
#     db: Session = Depends(get_db)
# ):
#     return service.update_purchase(
#         db,
#         purchase_id,
#         request
#     )


@router.delete(
    "/{purchase_id}",
    dependencies=[Depends(require_permission("purchase:delete"))]
)
def delete_purchase(
    purchase_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_purchase(
        db,
        purchase_id
    )