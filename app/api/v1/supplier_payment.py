from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.supplier_payment_schema import (
    SupplierPaymentCreate,
    SupplierPaymentUpdate,
    SupplierPaymentResponse,
)

from app.services.supplier_payment_service import (
    SupplierPaymentService,
)

router = APIRouter(
    prefix="/supplier-payments",
    tags=["Supplier Payments"]
)

service = SupplierPaymentService()


@router.post(
    "",
    response_model=SupplierPaymentResponse
)
def create_supplier_payment(
    supplier_payment: SupplierPaymentCreate,
    db: Session = Depends(get_db)
):
    return service.create(
        db,
        supplier_payment
    )


@router.get(
    "",
    response_model=List[SupplierPaymentResponse]
)
def get_all_supplier_payments(
    db: Session = Depends(get_db)
):
    return service.get_all(db)


@router.get(
    "/{supplier_payment_id}",
    response_model=SupplierPaymentResponse
)
def get_supplier_payment(
    supplier_payment_id: int,
    db: Session = Depends(get_db)
):
    supplier_payment = service.get_by_id(
        db,
        supplier_payment_id
    )

    if not supplier_payment:
        raise HTTPException(
            status_code=404,
            detail="Supplier Payment not found"
        )

    return supplier_payment


@router.put(
    "/{supplier_payment_id}",
    response_model=SupplierPaymentResponse
)
def update_supplier_payment(
    supplier_payment_id: int,
    supplier_payment: SupplierPaymentUpdate,
    db: Session = Depends(get_db)
):
    updated_supplier_payment = service.update(
        db,
        supplier_payment_id,
        supplier_payment
    )

    if not updated_supplier_payment:
        raise HTTPException(
            status_code=404,
            detail="Supplier Payment not found"
        )

    return updated_supplier_payment


@router.delete(
    "/{supplier_payment_id}"
)
def delete_supplier_payment(
    supplier_payment_id: int,
    db: Session = Depends(get_db)
):
    deleted = service.delete(
        db,
        supplier_payment_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Supplier Payment not found"
        )

    return {
        "message": "Supplier Payment deleted successfully"
    }