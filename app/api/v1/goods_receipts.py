from typing import List

from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.goods_receipt_schema import (
    GoodsReceiptCreate,
    GoodsReceiptResponse
)

from app.services.goods_receipt_service import service


router = APIRouter(
    prefix="/goods-receipts",
    tags=["Goods Receipts"]
)


# --------------------------------------------------------
# Create Goods Receipt
# --------------------------------------------------------

@router.post(
    "/",
    response_model=GoodsReceiptResponse
)
def create_goods_receipt(
    request: GoodsReceiptCreate,
    db: Session = Depends(get_db)
):

    return service.create(
        db,
        request
    )


# --------------------------------------------------------
# Get All Goods Receipts
# --------------------------------------------------------

@router.get(
    "/",
    response_model=List[GoodsReceiptResponse]
)
def get_all_goods_receipts(
    db: Session = Depends(get_db)
):

    return service.get_all(
        db
    )


# --------------------------------------------------------
# Get Goods Receipt By ID
# --------------------------------------------------------

@router.get(
    "/{receipt_id}",
    response_model=GoodsReceiptResponse
)
def get_goods_receipt(
    receipt_id: int,
    db: Session = Depends(get_db)
):

    return service.get_by_id(
        db,
        receipt_id
    )


# --------------------------------------------------------
# Delete Goods Receipt
# --------------------------------------------------------

@router.delete(
    "/{receipt_id}"
)
def delete_goods_receipt(
    receipt_id: int,
    db: Session = Depends(get_db)
):

    return service.delete(
        db,
        receipt_id
    )