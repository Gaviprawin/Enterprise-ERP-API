from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.purchase_return_schema import (
    PurchaseReturnCreate,
    PurchaseReturnResponse
)

from app.services.purchase_return_service import service


router = APIRouter(
    prefix="/purchase-returns",
    tags=["Purchase Returns"]
)


# ---------------------------------------------------------
# Create Purchase Return
# ---------------------------------------------------------

@router.post(
    "/",
    response_model=PurchaseReturnResponse
)
def create_purchase_return(
    request: PurchaseReturnCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        request
    )


# ---------------------------------------------------------
# Get All Purchase Returns
# ---------------------------------------------------------

@router.get(
    "/",
    response_model=List[PurchaseReturnResponse]
)
def get_all_purchase_returns(
    db: Session = Depends(get_db)
):

    return service.get_all(
        db
    )


# ---------------------------------------------------------
# Get Purchase Return By ID
# ---------------------------------------------------------

@router.get(
    "/{return_id}",
    response_model=PurchaseReturnResponse
)
def get_purchase_return(
    return_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        return_id
    )


# ---------------------------------------------------------
# Delete Purchase Return
# ---------------------------------------------------------

@router.delete(
    "/{return_id}"
)
def delete_purchase_return(
    return_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        return_id
    )