from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.sales_quotation_schema import (
    SalesQuotationCreate,
    SalesQuotationUpdate,
    SalesQuotationResponse
)

from app.services.sales_quotation_service import service


router = APIRouter(
    prefix="/sales-quotations",
    tags=["Sales Quotations"]
)


# -----------------------------
# Create
# -----------------------------

@router.post(
    "",
    response_model=SalesQuotationResponse
)
def create_sales_quotation(
    request: SalesQuotationCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        request
    )


# -----------------------------
# Get All
# -----------------------------

@router.get(
    "",
    response_model=list[SalesQuotationResponse]
)
def get_all_sales_quotations(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


# -----------------------------
# Get By ID
# -----------------------------

@router.get(
    "/{quotation_id}",
    response_model=SalesQuotationResponse
)
def get_sales_quotation(
    quotation_id: int,
    db: Session = Depends(get_db)
):
    return service.get_by_id(
        db,
        quotation_id
    )


# -----------------------------
# Update
# -----------------------------

@router.put(
    "/{quotation_id}",
    response_model=SalesQuotationResponse
)
def update_sales_quotation(
    quotation_id: int,
    request: SalesQuotationUpdate,
    db: Session = Depends(get_db)
):
    return service.update(
        db,
        quotation_id,
        request
    )


# -----------------------------
# Delete
# -----------------------------

@router.delete(
    "/{quotation_id}"
)
def delete_sales_quotation(
    quotation_id: int,
    db: Session = Depends(get_db)
):
    return service.delete(
        db,
        quotation_id
    )