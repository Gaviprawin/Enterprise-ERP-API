from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.permission_dependency import require_permission

from app.schemas.purchase_quotation_schema import (
    PurchaseQuotationCreate,
    PurchaseQuotationResponse
)

from app.services.purchase_quotation_service import service


router = APIRouter(
    prefix="/purchase-quotations",
    tags=["Purchase Quotations"]
)


@router.post(
    "/",
    response_model=PurchaseQuotationResponse,
    dependencies=[
        Depends(
            require_permission("purchasequotation:create")
        )
    ]
)
def create_purchase_quotation(
    request: PurchaseQuotationCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=List[PurchaseQuotationResponse],
    dependencies=[
        Depends(
            require_permission("purchasequotation:view")
        )
    ]
)
def get_purchase_quotations(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{quotation_id}",
    response_model=PurchaseQuotationResponse,
    dependencies=[
        Depends(
            require_permission("purchasequotation:view")
        )
    ]
)
def get_purchase_quotation(
    quotation_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        quotation_id
    )


@router.delete(
    "/{quotation_id}",
    dependencies=[
        Depends(
            require_permission("purchasequotation:delete")
        )
    ]
)
def delete_purchase_quotation(
    quotation_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        quotation_id
    )